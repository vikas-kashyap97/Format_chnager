from PIL import Image
import os
from pathlib import Path

def convert_images_to_webp(input_folder, output_folder=None, quality=85, supported_formats=None):
    """
    Convert all images (PNG, JPEG, JPG) in a folder to WebP format.
    
    Args:
        input_folder (str): Path to folder containing images
        output_folder (str, optional): Path for output folder. Defaults to input_folder + '_webp'
        quality (int): WebP quality (1-100). Default is 85 for good balance
        supported_formats (list, optional): List of formats to convert. Default is ['png', 'jpg', 'jpeg']
    
    Returns:
        dict: Conversion statistics
    """
    
    # Default supported formats
    if supported_formats is None:
        supported_formats = ['png', 'jpg', 'jpeg']
    
    # Validate input folder
    input_path = Path("./Club Cottage")
    if not input_path.exists() or not input_path.is_dir():
        raise ValueError(f"Input folder '{input_folder}' does not exist or is not a directory")
    
    # Set output folder (default: same name + '_webp')
    # Output folder = same as input folder
    if output_folder is None:
        output_path = input_path
    else:
        output_path = Path(output_folder)

    
    # Create output folder if it doesn't exist
    output_path.mkdir(parents=True, exist_ok=True)
    
    # Statistics tracking
    stats = {
        'total_found': 0,
        'converted': 0,
        'failed': 0,
        'by_format': {}
    }
    
    # Find all supported image files
    image_files = []
    for fmt in supported_formats:
        # Find both lowercase and uppercase extensions
        image_files.extend(input_path.glob(f'*.{fmt}'))
        image_files.extend(input_path.glob(f'*.{fmt.upper()}'))
    
    # Remove duplicates and sort
    image_files = sorted(set(image_files))
    stats['total_found'] = len(image_files)
    
    print(f"🔍 Found {stats['total_found']} images in '{input_folder}'")
    print(f"📁 Output folder: '{output_path}'")
    print(f"⚙️  Quality setting: {quality}%")
    print(f"🎨 Supported formats: {', '.join([f.upper() for f in supported_formats])}\n")
    
    # Convert each image to WebP
    for image_file in image_files:
        file_format = image_file.suffix.lower().replace('.', '')
        
        # Track by format
        if file_format not in stats['by_format']:
            stats['by_format'][file_format] = {'converted': 0, 'failed': 0}
        
        try:
            # Open the image
            with Image.open(image_file) as img:
                # Convert to RGB if necessary (WebP supports RGB and RGBA)
                # JPEG images are always RGB or grayscale
                # PNG images might be RGBA, P (palette), or LA (grayscale + alpha)
                
                if img.mode in ('RGBA', 'LA'):
                    # Keep transparency for PNG with alpha channel
                    webp_file = output_path / f"{image_file.stem}.webp"
                    img.save(webp_file, 'WEBP', quality=quality, method=6)
                    
                elif img.mode == 'P':
                    # Convert palette images to RGBA to preserve transparency
                    img = img.convert('RGBA')
                    webp_file = output_path / f"{image_file.stem}.webp"
                    img.save(webp_file, 'WEBP', quality=quality, method=6)
                    
                elif img.mode in ('RGB', 'L'):
                    # Standard RGB or grayscale conversion
                    webp_file = output_path / f"{image_file.stem}.webp"
                    img.save(webp_file, 'WEBP', quality=quality, method=6)
                    
                else:
                    # Convert any other mode to RGB
                    img = img.convert('RGB')
                    webp_file = output_path / f"{image_file.stem}.webp"
                    img.save(webp_file, 'WEBP', quality=quality, method=6)
                
                # Get file sizes for comparison
                original_size = image_file.stat().st_size
                new_size = webp_file.stat().st_size
                reduction = ((original_size - new_size) / original_size) * 100
                
                print(f"✅ [{file_format.upper()}] {image_file.name} → {webp_file.name}")
                print(f"   Size: {original_size/1024:.1f}KB → {new_size/1024:.1f}KB ({reduction:.1f}% reduction)\n")
                
                stats['converted'] += 1
                stats['by_format'][file_format]['converted'] += 1
                
        except Exception as e:
            print(f"❌ [{file_format.upper()}] Failed to convert {image_file.name}: {str(e)}\n")
            stats['failed'] += 1
            stats['by_format'][file_format]['failed'] += 1
    
    # Print summary
    print("="*60)
    print("📊 Conversion Summary:")
    print(f"   Total images found: {stats['total_found']}")
    print(f"   Successfully converted: {stats['converted']}")
    print(f"   Failed conversions: {stats['failed']}")
    print("\n   By format:")
    for fmt, counts in stats['by_format'].items():
        print(f"      {fmt.upper()}: {counts['converted']} converted, {counts['failed']} failed")
    print("="*60)
    
    return stats


# ========================================
# CONVENIENCE FUNCTIONS
# ========================================

def convert_png_only(input_folder, output_folder=None, quality=85):
    """Convert only PNG files"""
    return convert_images_to_webp(input_folder, output_folder, quality, supported_formats=['png'])


def convert_jpeg_only(input_folder, output_folder=None, quality=85):
    """Convert only JPEG/JPG files"""
    return convert_images_to_webp(input_folder, output_folder, quality, supported_formats=['jpg', 'jpeg'])


def convert_all_images(input_folder, output_folder=None, quality=85):
    """Convert PNG, JPEG, and JPG files"""
    return convert_images_to_webp(input_folder, output_folder, quality, supported_formats=['png', 'jpg', 'jpeg'])


# ========================================
# USAGE EXAMPLES
# ========================================

if __name__ == "__main__":
    # Example 1: Convert all image types (PNG, JPEG, JPG)
    # convert_all_images("./my_images")
    
    # Example 2: Convert only PNG files
    # convert_png_only("./my_images")
    
    # Example 3: Convert only JPEG/JPG files
    # convert_jpeg_only("./my_images")
    
    # Example 4: Custom output folder and quality
    # convert_all_images("./my_images", "./webp_output", quality=90)
    
    # Example 5: Specific formats only
    # convert_images_to_webp("./my_images", supported_formats=['png', 'jpg'])
    
    # YOUR USAGE: Replace with your folder path
    input_folder = "./images"  # Change this to your folder path
    
    try:
        # Convert all supported formats
        convert_all_images(input_folder, quality=85)
        print("\n🎉 Conversion completed successfully!")
        
    except Exception as e:
        print(f"\n🚨 Error: {str(e)}")