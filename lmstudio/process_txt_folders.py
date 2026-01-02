import os
from openai import OpenAI

INPUT_FOLDER = "./images"
OUTPUT_FOLDER = "./output"
MODEL = "gemma-3-12b-it"

PROMPT = (
    "Répond moi avec cette mise en page :\n"
    "-Sujet du document\n"
    "-Personnes concernées\n"
    "-Détails\n" \
    "N'ajoute rien d'autre (que sela soit en début ou fin de réponse, même les formules de politesses ou autres).\n"
)

client = OpenAI(base_url="http://127.0.0.1:1234/v1", api_key="lm-studio")

def process_folder(input_folder, output_folder):
    os.makedirs(output_folder, exist_ok=True)
    for subdir in os.listdir(input_folder):
        subdir_path = os.path.join(input_folder, subdir)
        if os.path.isdir(subdir_path):
            txt_file = os.path.join(subdir_path, f"{subdir}.txt")
            if os.path.isfile(txt_file):
                with open(txt_file, "r", encoding="utf-8") as f:
                    content = f.read()
                messages = [
                    {"role": "system", "content": "Tu es un assistant utile."},
                    {"role": "user", "content": f"{content}\n\n{PROMPT}"}
                ]
                try:
                    response = client.chat.completions.create(
                        model=MODEL,
                        messages=messages,
                    )
                    answer = response.choices[0].message.content
                except Exception as e:
                    answer = f"Erreur lors de l'appel au modèle : {e}"

                output_file = os.path.join(output_folder, f"{subdir}.txt")
                with open(output_file, "w", encoding="utf-8") as out_f:
                    out_f.write(answer)

if __name__ == "__main__":
    process_folder(INPUT_FOLDER, OUTPUT_FOLDER)