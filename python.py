def read_and_modify_file():
    """
    Read a file, modify its content, and write to a new file with error handling.
    """
    print("📁 File Read & Write Challenge 🖋️")
    print("=" * 50)
    
    while True:
        try:
            # Get filename from user
            filename = input("Enter the filename to read: ").strip()
            
            if not filename:
                print("❌ Error: Filename cannot be empty. Please try again.\n")
                continue
            
            # Read the file
            print(f"📖 Reading file: {filename}")
            with open(filename, 'r', encoding='utf-8') as file:
                content = file.read()
            
            # If we get here, file was read successfully
            break
            
        except FileNotFoundError:
            print(f"❌ Error: File '{filename}' not found. Please check the filename and try again.\n")
        except PermissionError:
            print(f"❌ Error: Permission denied to read '{filename}'. Check file permissions.\n")
        except UnicodeDecodeError:
            print(f"❌ Error: Cannot decode file '{filename}'. It might be a binary file.\n")
        except IsADirectoryError:
            print(f"❌ Error: '{filename}' is a directory, not a file.\n")
        except Exception as e:
            print(f"❌ Unexpected error: {e}. Please try again.\n")
    
    # Modify the content (example modifications)
    print("\n🔄 Modifying file content...")
    modified_content = modify_content(content)
    
    # Get output filename
    while True:
        output_filename = input("\nEnter output filename (or press Enter for 'modified_output.txt'): ").strip()
        if not output_filename:
            output_filename = "modified_output.txt"
        
        if output_filename == filename:
            print("❌ Error: Output filename cannot be the same as input filename. Please choose a different name.")
            continue
        
        try:
            # Try to write to the file
            with open(output_filename, 'w', encoding='utf-8') as output_file:
                output_file.write(modified_content)
            
            print(f"✅ Success! Modified content written to: {output_filename}")
            print(f"📊 Original file size: {len(content)} characters")
            print(f"📊 Modified file size: {len(modified_content)} characters")
            break
            
        except PermissionError:
            print(f"❌ Error: Permission denied to write to '{output_filename}'. Choose a different filename.")
        except Exception as e:
            print(f"❌ Error writing to file: {e}. Please try a different filename.")

def modify_content(content):
    """
    Modify the file content with various transformations.
    Returns the modified content.
    """
    # Example modifications - you can customize these
    modifications = [
        ("  ", " "),  # Remove double spaces
        ("\n\n\n", "\n\n"),  # Remove triple newlines
    ]
    
    # Apply modifications
    modified = content
    for old, new in modifications:
        modified = modified.replace(old, new)
    
    # Add header and footer
    header = "=== MODIFIED FILE CONTENT ===\n"
    footer = f"\n=== END OF FILE - Modified on {get_current_timestamp()} ==="
    
    return header + modified + footer

def get_current_timestamp():
    """Return current timestamp in readable format."""
    from datetime import datetime
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def display_file_preview(content, modified_content):
    """Display a preview of original vs modified content."""
    print("\n" + "=" * 60)
    print("📋 CONTENT PREVIEW:")
    print("=" * 60)
    
    print("ORIGINAL (first 200 chars):")
    print("-" * 30)
    print(content[:200] + "..." if len(content) > 200 else content)
    
    print("\nMODIFIED (first 200 chars):")
    print("-" * 30)
    print(modified_content[:200] + "..." if len(modified_content) > 200 else modified_content)
    print("=" * 60)

def main():
    """Main program function."""
    print("🚀 File Processing Program")
    print("This program reads a file, modifies its content, and writes to a new file.")
    print("It includes comprehensive error handling for various file operations.\n")
    
    try:
        read_and_modify_file()
        
        # Ask if user wants to process another file
        while True:
            another = input("\nDo you want to process another file? (yes/no): ").lower().strip()
            if another in ['yes', 'y']:
                print("\n" + "=" * 50)
                read_and_modify_file()
            elif another in ['no', 'n']:
                print("👋 Thank you for using the File Processor! Goodbye!")
                break
            else:
                print("Please enter 'yes' or 'no'.")
                
    except KeyboardInterrupt:
        print("\n\n⏹️ Program interrupted by user. Goodbye!")
    except Exception as e:
        print(f"\n💥 Unexpected error in main program: {e}")

# Run the program
if __name__ == "__main__":
    main()