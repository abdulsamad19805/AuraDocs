import os # This helps safely handle paths
from google import genai # We install the api to get the specific title for the pdf
from pypdf import PdfReader # We extract text from the pdf through this function

data = genai.Client(api_key = '**YOUR API KEY HERE**') # The api key


def extract_pdf_content(file):
    try: # We use exception handling so the program doesn't crash.
        read = PdfReader(file) # Accessing the file
        first_page = read.pages[0] # Reading the first page
        wordings = first_page.extract_text() # Extracting text from the first page.
        return wordings[:500].strip() # Upped to 500 characters so the AI has enough context!
    except Exception as e:
        print(f"Error reading PDF file: {e}") # If we can't read the pdf
        return None
    
def get_category_from_ai(text_snippet):
    prompt = f"""
    Analyze the following text snippet extracted from a document. 
    Based on its content, categorize it into exactly ONE of these specific folders:
    Math, Computer Science, Finance, Confidential, General
    
    Just respond with ONLY the clean folder name from the list above. 
    Do not add any punctuation, intro sentences, or explanations.
    
    Document text snippet:
    {text_snippet}
    """
    try:
        response = data.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt
        )
        return response.text.strip()
    except Exception as e:
        print(f"API Error: {e}")
        return "General"


target_file = file
 
if os.path.exists(target_file):
    print(f"Reading content from {target_file}...")
    snippet = extract_pdf_content(target_file)
    
    if snippet:
        print("Sending snippet to Gemini for organization analysis...")
        folder_destination = get_category_from_ai(snippet)
        print(f"Result: AI selected the folder -> '{folder_destination}'")
        
        # WE ARE PHYSICALLY CREATING FOLDERS AND MOVING THE PDF FILE 
        try:
            #We create the category folder if it doesn't exist yet
            os.makedirs(folder_destination, exist_ok=True)
            
            #WE build the new path 
            new_destination_path = os.path.join(folder_destination, target_file)
            
            #Then physically move the PDF file
            os.rename(target_file, new_destination_path)
            print(f"Success! Physically moved '{target_file}' into the '{folder_destination}' folder.")#if correctly moved
            
        except Exception as file_error:
            print(f"Could not move file: {file_error}")#if not moved.
            
    else:
        print("Could not extract text from the file.")#if unable to extract the data from the PDF
else:
    print(f"File '{target_file}' not found. Please put a test PDF in this directory and update the target_file variable!")
