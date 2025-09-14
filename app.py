import gradio as gr
import cv2
import numpy as np
from paddleocr import PaddleOCR
from PIL import Image
import io

# Initialize PaddleOCR with support for multiple languages
# Russian, English, and Kazakh (using Russian model as base for Cyrillic)
ocr = PaddleOCR(lang='ru')

def process_image(image):
    """
    Process uploaded image with PaddleOCR
    """
    if image is None:
        return "Please upload an image first."
    
    try:
        # Convert PIL image to numpy array
        img_array = np.array(image)
        
        # Run OCR
        result = ocr.ocr(img_array, cls=True)
        
        # Extract text from results
        extracted_text = []
        if result and result[0]:
            for line in result[0]:
                if line and len(line) >= 2:
                    text = line[1][0]  # Extract text
                    confidence = line[1][1]  # Extract confidence
                    extracted_text.append(f"{text} (confidence: {confidence:.2f})")
        
        if extracted_text:
            return "\n".join(extracted_text)
        else:
            return "No text detected in the image."
            
    except Exception as e:
        return f"Error processing image: {str(e)}"

def process_pdf(pdf_file):
    """
    Process uploaded PDF file
    """
    if pdf_file is None:
        return "Please upload a PDF file first."
    
    try:
        from pdf2image import convert_from_path
        import tempfile
        import os
        
        # Convert PDF to images
        images = convert_from_path(pdf_file.name)
        
        all_text = []
        for i, image in enumerate(images):
            img_array = np.array(image)
            result = ocr.ocr(img_array, cls=True)
            
            page_text = []
            if result and result[0]:
                for line in result[0]:
                    if line and len(line) >= 2:
                        text = line[1][0]
                        confidence = line[1][1]
                        page_text.append(f"{text} (confidence: {confidence:.2f})")
            
            if page_text:
                all_text.append(f"--- Page {i+1} ---")
                all_text.extend(page_text)
                all_text.append("")  # Empty line between pages
        
        if all_text:
            return "\n".join(all_text)
        else:
            return "No text detected in the PDF."
            
    except Exception as e:
        return f"Error processing PDF: {str(e)}"

# Create Gradio interface
with gr.Blocks(title="OCR Pipeline 2.0 - Russian, Kazakh & English") as demo:
    gr.Markdown("""
    # 🔍 OCR Pipeline 2.0
    
    Upload images or PDFs to extract text in Russian, Kazakh, and English languages.
    
    **Supported formats:** JPG, PNG, PDF
    **Languages:** Russian, Kazakh, English
    """)
    
    with gr.Tab("Image OCR"):
        with gr.Row():
            with gr.Column():
                image_input = gr.Image(
                    label="Upload Image",
                    type="pil",
                    height=400
                )
                image_btn = gr.Button("Extract Text", variant="primary")
            
            with gr.Column():
                image_output = gr.Textbox(
                    label="Extracted Text",
                    lines=20,
                    max_lines=30,
                    show_copy_button=True
                )
        
        image_btn.click(
            fn=process_image,
            inputs=image_input,
            outputs=image_output
        )
    
    with gr.Tab("PDF OCR"):
        with gr.Row():
            with gr.Column():
                pdf_input = gr.File(
                    label="Upload PDF",
                    file_types=[".pdf"]
                )
                pdf_btn = gr.Button("Extract Text", variant="primary")
            
            with gr.Column():
                pdf_output = gr.Textbox(
                    label="Extracted Text",
                    lines=20,
                    max_lines=30,
                    show_copy_button=True
                )
        
        pdf_btn.click(
            fn=process_pdf,
            inputs=pdf_input,
            outputs=pdf_output
        )
    
    with gr.Tab("About"):
        gr.Markdown("""
        ## About this OCR Pipeline
        
        This is a minimal OCR testing interface built with:
        - **PaddleOCR**: For text recognition
        - **Gradio**: For the web interface
        - **OpenCV**: For image processing
        - **pdf2image**: For PDF processing
        
        ### Features:
        - Multi-language support (Russian, Kazakh, English)
        - Image and PDF processing
        - Confidence scores for each detected text
        - Clean, user-friendly interface
        
        ### Next Steps:
        - Add image preprocessing (deskew, denoise)
        - Implement accuracy measurement
        - Add batch processing capabilities
        """)

if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=7860,
        share=False,
        debug=True
    )
