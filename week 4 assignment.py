import os

def process_and_modify_file():
    
    input_filename = input("Enter the name of the file to read from ")
    
    name, extension = os.path.splitext(input_filename)
    output_filename = f"{name}_modified{extension}"

    try:
        with open(input_filename, 'r') as input_file:
            print(f"\nSuccessfully opened '{input_filename}' for reading.")
            
            content = input_file.read()
            
            modified_content = content.upper()
            header = "--- MODIFIED CONTENT (All Uppercase) ---\n"
            final_content = header + modified_content
            
        with open(output_filename, 'w') as output_file:
            output_file.write(final_content)
        
        print(f"Content from '{input_filename}' has been successfully modified and written to '{output_filename}'.")
        print("You can now open the new file to see the changes.")

    except FileNotFoundError:
        print(f"\nError: The file '{input_filename}' was not found.")
        print("Please make sure the file is in the same directory as this script and try again.")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")

if __name__ == "__main__":
    process_and_modify_file()
