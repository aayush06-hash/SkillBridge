import pytesseract
from PIL import Image
import io
import pymupdf
import cv2
import numpy as np

def preprocess_image(image):

    # Convert image into RGB format
    image = image.convert("RGB")

    # Convert image into a NumPy array
    image_array = np.array(image)

    # Convert RGB image into grayscale
    gray_image = cv2.cvtColor(
        image_array,
        cv2.COLOR_RGB2GRAY
    )

    # Reduce image noise
    denoised_image = cv2.fastNlMeansDenoising(
        gray_image,
        None,
        10,
        7,
        21
    )

    # Improve text and background separation
    processed_image = cv2.adaptiveThreshold(
        denoised_image,
        255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,
        31,
        11
    )

    return Image.fromarray(processed_image)

def extract_resume_text(pdf_path):

    document = pymupdf.open(pdf_path)

    text = ""

    for page in document:
        text = text + page.get_text()

    document.close()

    return text

def extract_uploaded_resume(uploaded_file):

    document = None

    try:

        document = pymupdf.open(
            stream=uploaded_file,
            filetype="pdf"
        )

        text = ""

        for page in document:

            page_text = page.get_text()

            if page_text.strip():
                text += page_text

            else:
                pix = page.get_pixmap(dpi=300)

                image_bytes = pix.tobytes("png")

                image = Image.open(io.BytesIO(image_bytes))

                processed_image = preprocess_image(image)

                ocr_text = pytesseract.image_to_string(
                    processed_image
                )

                text += ocr_text

        if not text.strip():

            raise ValueError(
                "No readable text found in the uploaded PDF. "
                "Please upload a clearer resume."
            )

        return text

    except Exception as e:

        raise ValueError(
            "The uploaded file is not a valid PDF or is corrupted. "
            "Please upload a valid PDF resume."
        ) from e

    finally:

        if document is not None:
            document.close()

def extract_image_text(image_file):

    try:

        image = Image.open(io.BytesIO(image_file))

        # Preprocess image before OCR
        processed_image = preprocess_image(image)

        # Extract text using Tesseract
        text = pytesseract.image_to_string(
            processed_image
        )

        if not text.strip():

            raise ValueError(
                "No readable text found in the uploaded image. "
                "Please upload a clearer resume."
            )

        return text

    except pytesseract.TesseractNotFoundError:

        raise RuntimeError(
            "Tesseract OCR is not installed or configured correctly."
        )

    except Exception as e:

        raise ValueError(
            f"Unable to process this image: {e}"
        ) 

if __name__ == "__main__":
    resume_text = extract_resume_text("DATA/resumes/sample_resume.pdf")
    print(resume_text)  