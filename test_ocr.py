#!/usr/bin/env python3
"""
Simple test script to verify OCR setup
"""

import numpy as np
from paddleocr import PaddleOCR
from PIL import Image, ImageDraw, ImageFont
import os

def create_test_image():
    """Create a simple test image with text"""
    # Create a white image
    img = Image.new('RGB', (400, 200), color='white')
    draw = ImageDraw.Draw(img)
    
    # Add some test text
    test_texts = [
        "Hello World!",
        "Привет мир!",
        "Сәлем дүние!",
        "OCR Test 123"
    ]
    
    y_position = 20
    for text in test_texts:
        draw.text((20, y_position), text, fill='black')
        y_position += 40
    
    return img

def test_ocr():
    """Test OCR functionality"""
    print("🔍 Testing OCR Setup...")
    
    try:
        # Initialize OCR
        print("Initializing PaddleOCR...")
        ocr = PaddleOCR(lang='en', use_angle_cls=False)
        print("✅ PaddleOCR initialized successfully!")
        
        # Create test image
        print("Creating test image...")
        test_img = create_test_image()
        
        # Save test image
        test_img.save("test_image.png")
        print("✅ Test image saved as 'test_image.png'")
        
        # Run OCR
        print("Running OCR on test image...")
        img_array = np.array(test_img)
        result = ocr.ocr(img_array, cls=True)
        
        # Process results
        if result and result[0]:
            print("✅ OCR completed successfully!")
            print("\n📝 Extracted text:")
            print("-" * 40)
            
            for line in result[0]:
                if line and len(line) >= 2:
                    text = line[1][0]
                    confidence = line[1][1]
                    print(f"Text: '{text}' | Confidence: {confidence:.2f}")
            
            print("-" * 40)
        else:
            print("❌ No text detected in the test image")
            
    except Exception as e:
        print(f"❌ Error during OCR test: {str(e)}")
        return False
    
    return True

def test_imports():
    """Test if all required packages are installed"""
    print("📦 Testing package imports...")
    
    packages = [
        ("gradio", "gr"),
        ("paddleocr", "PaddleOCR"),
        ("cv2", "cv2"),
        ("numpy", "np"),
        ("PIL", "Image"),
        ("pdf2image", "convert_from_path")
    ]
    
    all_good = True
    for package, alias in packages:
        try:
            __import__(package)
            print(f"✅ {package}")
        except ImportError as e:
            print(f"❌ {package}: {str(e)}")
            all_good = False
    
    return all_good

if __name__ == "__main__":
    print("🚀 OCR Pipeline 2.0 - Setup Test")
    print("=" * 50)
    
    # Test imports
    if not test_imports():
        print("\n❌ Some packages are missing. Please install them first.")
        exit(1)
    
    print("\n" + "=" * 50)
    
    # Test OCR
    if test_ocr():
        print("\n🎉 All tests passed! Your OCR setup is ready.")
        print("\nTo run the Gradio app:")
        print("python app.py")
    else:
        print("\n❌ OCR test failed. Please check your setup.")
