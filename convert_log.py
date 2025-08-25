import json

def convert_ai_studio_json_to_wiki(json_file_path, output_file_path):
    """
    Converts a Google AI Studio chat history from a JSON file into a 
    GitHub-compatible Wiki Markdown file.

    This version is generalized to handle both JSON-formatted text entries
    and plain text entries, and it filters out the model's internal
    thought processes.

    Args:
        json_file_path (str): The path to the input JSON file from Google AI Studio.
        output_file_path (str): The path for the output Markdown file.
    """
    try:
        with open(json_file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except FileNotFoundError:
        print(f"Error: The file '{json_file_path}' was not found.")
        return
    except json.JSONDecodeError as e:
        print(f"Error: Could not decode JSON from '{json_file_path}'. The file may be corrupt or not valid JSON. Details: {e}")
        return

    with open(output_file_path, 'w', encoding='utf-8') as f:
        f.write("# Google AI Studio Chat History\n\n")

        chunks = data.get("chunkedPrompt", {}).get("chunks", [])
        
        for chunk in chunks:
            role = chunk.get("role")
            text_content = chunk.get("text", "").strip()
            is_thought = chunk.get("isThought", False)

            # --- Skip irrelevant chunks ---
            # Skip model's internal thoughts or empty entries
            if is_thought or not text_content:
                continue

            # --- Write the role heading ---
            if role == "user":
                f.write("### 👤 User\n\n")
            elif role == "model":
                f.write("### ✨ Model\n\n")
            else:
                # Skip chunks without a clear role
                continue

            # --- Process and write the content ---
            message_to_write = ""
            try:
                # Try to parse the text as a JSON object, like in the first example
                text_json = json.loads(text_content)
                output = text_json.get("output", {})
                message_lines = output.get("message", [])
                state_lines = output.get("state", [])
                
                # Reconstruct the message from parts if available
                if message_lines:
                    message_to_write = "\n".join(message_lines)
                
                # Prepend state if it exists
                if state_lines:
                    state_str = ", ".join(state_lines)
                    message_to_write = f"**State:** {state_str}\n\n{message_to_write}"

            except (json.JSONDecodeError, TypeError):
                # If it fails, treat it as plain text, like in the second example
                message_to_write = text_content

            # --- Format as a blockquote and write to file ---
            if message_to_write:
                # Ensure every line in the message starts with the blockquote symbol
                blockquote_lines = [f"> {line}" for line in message_to_write.split('\n')]
                f.write("\n".join(blockquote_lines) + "\n\n")

    print(f"✅ Successfully converted '{json_file_path}' to '{output_file_path}'")

# --- Example Usage ---
# To use this script:
# 1. Save it as a Python file (e.g., `convert_log.py`).
# 2. Place your JSON file (e.g., `Axiomatic_Art_Genesis.json`) in the same directory.
# 3. Change the filenames in the line below to match your files.
# 4. Run the script from your terminal: python convert_log.py
convert_ai_studio_json_to_wiki("Axiomatic_Art_Genesis.json", "wiki_output.md")