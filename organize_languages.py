import collections


def organize_languages(language_list):
    """
    Organizes a list of language names into a hierarchical structure
    based on script and a simplified language family.
    """
    
    # --- Simplified Mappings ---
    script_mapping = {
        "English": "Latin_Script",
        "Spanish": "Latin_Script",
        "French": "Latin_Script",
        "German": "Latin_Script",
        "Italian": "Latin_Script",
        "Portuguese": "Latin_Script",
        "Dutch": "Latin_Script",
        "Polish": "Latin_Script",
        "Czech": "Latin_Script",
        "Swedish": "Latin_Script",
        "Norwegian": "Latin_Script",
        "Danish": "Latin_Script",
        "Finnish": "Latin_Script",
        "Hungarian": "Latin_Script",
        "Turkish": "Latin_Script",
        "Vietnamese": "Latin_Script",
        "Hausa": "Latin_Script",
        "Swahili": "Latin_Script",
        "Yoruba": "Latin_Script",
        "Zulu": "Latin_Script",

        "Russian": "Cyrillic_Script",
        "Ukrainian": "Cyrillic_Script",
        "Bulgarian": "Cyrillic_Script",
        "Serbian": "Cyrillic_Script",
        "Macedonian": "Cyrillic_Script",
        "Kazakh": "Cyrillic_Script",
        "Kyrgyz": "Cyrillic_Script",
        "Mongolian": "Cyrillic_Script",

        "Arabic": "Arabic_Script",
        "Farsi": "Arabic_Script",
        "Urdu": "Arabic_Script",
        "Sindhi": "Arabic_Script",
        "Pashto": "Arabic_Script",
        "Kurdish": "Arabic_Script",

        "Hebrew": "Hebrew_Script",

        "Greek": "Greek_Script",

        "Armenian": "Armenian_Script",

        "Georgian": "Georgian_Script",

        "Amharic": "Ethiopic_Script",
        "Tigrinya": "Ethiopic_Script",

        "Japanese": "Japanese_Scripts",
        "Korean": "Korean_Script",
        "Chinese (Mandarin)": "Han_Script",
        "Chinese (Cantonese)": "Han_Script",

        "Devanagari": "Devanagari_Script",
        "Hindi": "Devanagari_Script",
        "Marathi": "Devanagari_Script",
        "Nepali": "Devanagari_Script",
        "Sanskrit": "Devanagari_Script",

        "Bengali": "Bengali_Script",
        "Tamil": "Tamil_Script",
        "Telugu": "Telugu_Script",
        "Kannada": "Kannada_Script",
        "Malayalam": "Malayalam_Script",

        "Thai": "Thai_Script",
        "Lao": "Lao_Script",
        "Khmer": "Khmer_Script",

        "Tibetan": "Tibetan_Script",
        "Burmese": "Myanmar_Script",
    }

    family_mapping = {
        "English": "Indo-European",
        "Spanish": "Indo-European",
        "French": "Indo-European",
        "German": "Indo-European",
        "Italian": "Indo-European",
        "Portuguese": "Indo-European",
        "Dutch": "Indo-European",
        "Polish": "Indo-European",
        "Czech": "Indo-European",
        "Swedish": "Indo-European",
        "Norwegian": "Indo-European",
        "Danish": "Indo-European",
        "Russian": "Indo-European",
        "Ukrainian": "Indo-European",
        "Bulgarian": "Indo-European",
        "Serbian": "Indo-European",
        "Macedonian": "Indo-European",
        "Greek": "Indo-European",
        "Farsi": "Indo-European",
        "Urdu": "Indo-European",
        "Hindi": "Indo-European",
        "Marathi": "Indo-European",
        "Nepali": "Indo-European",
        "Sanskrit": "Indo-European",
        "Bengali": "Indo-European",

        "Arabic": "Afro-Asiatic",
        "Hebrew": "Afro-Asiatic",
        "Amharic": "Afro-Asiatic",
        "Tigrinya": "Afro-Asiatic",
        "Hausa": "Afro-Asiatic",

        "Finnish": "Uralic",
        "Hungarian": "Uralic",

        "Turkish": "Turkic",
        "Kazakh": "Turkic",
        "Kyrgyz": "Turkic",

        "Japanese": "Japonic",
        "Korean": "Koreanic",
        "Chinese (Mandarin)": "Sino-Tibetan",
        "Chinese (Cantonese)": "Sino-Tibetan",
        "Tibetan": "Sino-Tibetan",
        "Burmese": "Sino-Tibetan",
        "Thai": "Tai-Kadai",
        "Lao": "Tai-Kadai",
        "Vietnamese": "Austroasiatic",
        "Khmer": "Austroasiatic",

        "Swahili": "Niger-Congo",
        "Yoruba": "Niger-Congo",
        "Zulu": "Niger-Congo",

        "Armenian": "Indo-European",
        "Georgian": "Kartvelian",

        "Pashto": "Indo-European",
        "Sindhi": "Indo-European",
        "Kurdish": "Indo-European",
        "Tamil": "Dravidian",
        "Telugu": "Dravidian",
        "Kannada": "Dravidian",
        "Malayalam": "Dravidian",
        "Mongolian": "Mongolic",
    }

    organized_data = collections.defaultdict(lambda: collections.defaultdict(list))
    unknown_languages = []

    for lang in language_list:
        script = script_mapping.get(lang)
        family = family_mapping.get(lang)

        if script and family:
            organized_data[script][family].append(lang)
        elif script:
            organized_data[script]["Unknown_Family"].append(lang)
        else:
            unknown_languages.append(lang)

    final_organized_data = {
        script: dict(families) for script, families in organized_data.items()
    }

    return final_organized_data, unknown_languages


def print_organized_languages(organized_data):
    print("--- Organized Languages ---")
    for script, families in organized_data.items():
        print(f"\n## {script.replace('_', ' ')}:")
        print("---")
        for family, languages in families.items():
            print(f"### {family.replace('_', ' ')}:")
            for lang in sorted(languages):
                print(f"- {lang}")


def main():
    my_languages = [
        "English", "Spanish", "French", "German", "Russian", "Arabic",
        "Japanese", "Korean", "Chinese (Mandarin)", "Hindi", "Swahili",
        "Turkish", "Finnish", "Hungarian", "Hebrew", "Greek", "Armenian",
        "Georgian", "Amharic", "Vietnamese", "Thai", "Urdu", "Farsi",
        "Kazakh", "Mongolian", "Polish", "Italian", "Portuguese",
        "Dutch", "Czech", "Swedish", "Norwegian", "Danish", "Ukrainian",
        "Bulgarian", "Serbian", "Macedonian", "Kyrgyz", "Pashto",
        "Sindhi", "Kurdish", "Tamil", "Telugu", "Kannada", "Malayalam",
        "Yoruba", "Zulu", "Burmese", "Khmer", "Lao", "Sanskrit", "Marathi",
        "Nepali", "Devanagari"
    ]

    organized_results, unassigned = organize_languages(my_languages)
    print_organized_languages(organized_results)

    if unassigned:
        print("\n--- Unassigned Languages (Missing mapping data) ---")
        for lang in sorted(unassigned):
            print(f"- {lang}")


if __name__ == "__main__":
    main()
