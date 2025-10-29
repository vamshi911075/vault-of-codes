import textwrap
import os
from google import genai
from google.genai.errors import APIError

def get_user_inputs():
    """Prompts the user to enter the required creative elements and the AI's persona."""
    print("=" * 60)
    print("✍ Enter Your Story Prompt Specifications")
    print("=" * 60)

    # Inputs
    role = input("1. AI Persona/Role (e.g., A Literary Agent, A Comic Book Writer): ").strip()
    genre = input("2. Primary Genre (e.g., Sci-Fi, Historical Fantasy): ").strip()
    theme = input("3. Key Theme/Concept (e.g., The Cost of Immortality): ").strip()
    character = input("4. Central Character Type (e.g., A seasoned mercenary): ").strip()
    conflict = input("5. Required Plot Element/Conflict (e.g., A betrayal by a trusted ally): ").strip()

    return role, genre, theme, character, conflict


def generate_story_prompt(role, genre, theme, character, conflict):
    """Constructs the detailed, structured prompt text for the LLM."""

    # 1. Define the AI's Role and Goal
    role_and_goal = (
        f"Role and Goal: You are a professional *{role}*. "
        "Your goal is to develop three distinct, intriguing, and detailed story ideas "
        "based on the user's specifications. Each idea must provide a clear starting point for a narrative."
    )

    # 2. Define the User Specifications
    specifications = f"""
    User Specifications:
    * Primary Genre: *{genre}*
    * Key Theme/Concept: *{theme}*
    * Central Character Type: *{character}*
    * Required Plot Element/Conflict: *{conflict}*
    """

    # 3. Define the Output Requirements
    output_requirements = (
        "Output Requirements:\n"
        "* Format: Present the ideas as three separate, numbered prompts.\n"
        "* Detail: Each prompt must include a *Title Suggestion, a **Logline* (1-2 sentences summarizing the core conflict), and a *Suggested Opening Scene* (1-3 sentences describing where the story could begin).\n"
        "* Tone: The ideas should be atmospheric, thought-provoking, and directly integrate *ALL* of the specified user inputs. DO NOT include any introductory or concluding remarks; just the numbered prompts."
    )

    # Combine all parts into the final prompt text
    final_prompt = textwrap.dedent(f"""
    {role_and_goal}

    {specifications}

    {output_requirements}
    """).strip()

    return final_prompt


def get_ai_story_ideas(prompt_text):
    """Connects to the Gemini model and generates the story ideas."""
    try:
        # Check if API Key is set
        if not os.getenv("GEMINI_API_KEY"):
            return "ERROR: GEMINI_API_KEY environment variable not found. Please set your key to run the AI model."

        # Initialize the Gemini client
        client = genai.Client()

        # Choose a model suitable for creative tasks
        model = 'gemini-2.5-flash' 
        
        # Configure for high creativity and set the prompt
        response = client.models.generate_content(
            model=model,
            contents=prompt_text,
            config={"temperature": 0.8}  # Higher temperature increases creativity/variation
        )

        return response.text

    except APIError as e:
        return f"An API Error occurred: {e}"
    except Exception as e:
        return f"An unexpected error occurred: {e}"


# --- MAIN EXECUTION ---

if __name__ == "__main__":
    # 1. Get user input
    AI_ROLE, PRIMARY_GENRE, KEY_THEME, CENTRAL_CHARACTER, REQUIRED_CONFLICT = get_user_inputs()

    # 2. Generate the full prompt string
    generated_prompt_text = generate_story_prompt(
        AI_ROLE,
        PRIMARY_GENRE,
        KEY_THEME,
        CENTRAL_CHARACTER,
        REQUIRED_CONFLICT
    )

    print("\n" + "=" * 60)
    print("🧠 Submitting Structured Prompt to the AI...")
    print("=" * 60)
    
    # Optional: print the prompt being submitted for verification
    # print(generated_prompt_text)

    # 3. Get the story ideas from the AI
    story_ideas = get_ai_story_ideas(generated_prompt_text)

    # 4. Print the final result (the AI's creative output)
    print("\n" + "=" * 60)
    print("✨ Generated Story Ideas:")
    print("=" * 60)
    print(story_ideas)
    print("=" * 60)