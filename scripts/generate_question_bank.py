import json
import random
from pathlib import Path

random.seed(42)

question_bank = {}


def shuffle_options(options):
    shuffled = options[:]
    random.shuffle(shuffled)
    return shuffled


def generate_maths():
    questions = []
    idx = 1

    # Addition questions
    for i in range(20):
        a = 24 + i
        b = 11 + (i % 10)
        answer = a + b
        options = shuffle_options([answer, answer + 3, answer - 4, answer + 7])
        questions.append({
            "id": f"maths-add-{idx}",
            "subject": "maths",
            "type": "mcq",
            "question": f"What is {a} + {b}?",
            "options": options,
            "answer": answer,
            "explanation": "Add the two numbers digit by digit to find the total."
        })
        idx += 1

    # Subtraction
    for i in range(20):
        a = 90 + i
        b = 15 + (i % 12)
        answer = a - b
        options = shuffle_options([answer, answer - 6, answer + 5, answer + 11])
        questions.append({
            "id": f"maths-sub-{idx}",
            "subject": "maths",
            "type": "mcq",
            "question": f"Work out {a} - {b}.",
            "options": options,
            "answer": answer,
            "explanation": "Subtract the smaller number from the larger one to find the difference."
        })
        idx += 1

    # Multiplication
    for i in range(20):
        a = 6 + (i % 10)
        b = 4 + (i // 10) * 2 + (i % 4)
        answer = a * b
        options = shuffle_options([answer, answer - a, answer + b, answer + 6])
        questions.append({
            "id": f"maths-mul-{idx}",
            "subject": "maths",
            "type": "mcq",
            "question": f"Calculate {a} × {b}.",
            "options": options,
            "answer": answer,
            "explanation": "Use multiplication facts or repeated addition to find the product."
        })
        idx += 1

    # Division
    divisors = [4, 5, 6, 7, 8]
    dividend = 144
    for i in range(20):
        d = divisors[i % len(divisors)] + (i // len(divisors))
        answer = dividend // d
        options = shuffle_options([answer, answer - 2, answer + 3, answer + 5])
        questions.append({
            "id": f"maths-div-{idx}",
            "subject": "maths",
            "type": "mcq",
            "question": f"What is {dividend} ÷ {d}?",
            "options": options,
            "answer": answer,
            "explanation": "Division shares the total into equal groups of the divisor."
        })
        dividend += 12
        idx += 1

    # Percentages/Fractions short answer (10)
    percentages = [10, 15, 20, 25, 30, 35, 40, 45, 50, 60]
    bases = [80, 120, 150, 200, 60, 90, 75, 180, 220, 140]
    for i in range(10):
        percent = percentages[i]
        base = bases[i]
        answer = round(base * percent / 100, 2)
        questions.append({
            "id": f"maths-percent-{idx}",
            "subject": "maths",
            "type": "short",
            "question": f"What is {percent}% of {base}?",
            "answer": answer,
            "explanation": "Convert the percentage to a decimal and multiply by the amount."
        })
        idx += 1

    # Geometry/perimeter/area short answer (10)
    rectangles = [
        (12, 7),
        (14, 9),
        (10, 5),
        (16, 8),
        (18, 6),
        (13, 11),
        (9, 9),
        (20, 4),
        (15, 7),
        (22, 3),
    ]
    for length, width in rectangles:
        area = length * width
        questions.append({
            "id": f"maths-geo-{idx}",
            "subject": "maths",
            "type": "short",
            "question": f"A rectangle is {length} cm by {width} cm. What is its area in cm²?",
            "answer": area,
            "explanation": "Multiply length by width to find the area of a rectangle."
        })
        idx += 1

    assert len(questions) == 100, f"Expected 100 maths questions, got {len(questions)}"
    return questions


def expand_choice_items(data, subject, prefix):
    questions = []
    for idx, item in enumerate(data, start=1):
        q = {
            "id": f"{subject}-{prefix}-{idx}",
            "subject": subject,
            "type": "mcq",
            "question": item["question"],
            "options": shuffle_options(item["options"]),
            "answer": item["answer"],
            "explanation": item.get("explanation", "")
        }
        questions.append(q)
    return questions


def expand_short_items(data, subject, prefix):
    questions = []
    for idx, item in enumerate(data, start=1):
        q = {
            "id": f"{subject}-{prefix}-{idx}",
            "subject": subject,
            "type": "short",
            "question": item["question"],
            "answer": item["answer"],
            "explanation": item.get("explanation", "")
        }
        questions.append(q)
    return questions


def generate_english():
    synonyms = [
        ("happy", "cheerful"),
        ("brave", "courageous"),
        ("ancient", "old"),
        ("swift", "quick"),
        ("fragile", "delicate"),
        ("silent", "quiet"),
        ("expand", "grow"),
        ("assist", "help"),
        ("observe", "watch"),
        ("vivid", "bright"),
        ("complex", "complicated"),
        ("scarce", "rare"),
        ("eager", "keen"),
        ("gloomy", "dark"),
        ("tiny", "small"),
        ("vital", "important"),
        ("drowsy", "sleepy"),
        ("massive", "huge"),
        ("begin", "start"),
        ("reply", "answer"),
        ("purchase", "buy"),
        ("assist", "aid"),
        ("glance", "peek"),
        ("rumble", "growl"),
        ("wealthy", "rich"),
    ]
    synonym_pool = ["cheerful", "timid", "solemn", "loud", "courageous", "fragile", "delicate", "gigantic", "keen", "sleepy", "rapid", "angular", "distant", "helpful", "gentle", "rare", "swift", "bold", "bright", "silent", "ancient", "modern", "eager", "relaxed", "massive", "tiny", "vivid", "calm", "stormy", "curious"]
    synonym_questions = []
    for idx, (word, correct) in enumerate(synonyms, start=1):
        distractors = []
        for option in synonym_pool:
            if option != correct and option not in distractors:
                distractors.append(option)
            if len(distractors) == 3:
                break
        synonym_pool = synonym_pool[1:] + synonym_pool[:1]
        synonym_questions.append({
            "question": f"Which word is a synonym for '{word}'?",
            "options": shuffle_options([correct] + distractors),
            "answer": correct,
            "explanation": "A synonym has the same or a similar meaning."
        })
    antonyms = [
        {"question": "Choose the antonym of 'polite'.", "options": ["rude", "kind", "gentle", "bright"], "answer": "rude"},
        {"question": "Choose the antonym of 'expand'.", "options": ["shrink", "grow", "assist", "lift"], "answer": "shrink"},
        {"question": "Choose the antonym of 'calm'.", "options": ["agitated", "silent", "sleepy", "still"], "answer": "agitated"},
        {"question": "Choose the antonym of 'victory'.", "options": ["defeat", "success", "joy", "trophy"], "answer": "defeat"},
        {"question": "Choose the antonym of 'scarce'.", "options": ["plentiful", "rare", "brief", "narrow"], "answer": "plentiful"},
        {"question": "Choose the antonym of 'rigid'.", "options": ["flexible", "solid", "certain", "frozen"], "answer": "flexible"},
        {"question": "Choose the antonym of 'optimistic'.", "options": ["pessimistic", "hopeful", "bright", "lively"], "answer": "pessimistic"},
        {"question": "Choose the antonym of 'ancient'.", "options": ["modern", "old", "grand", "quiet"], "answer": "modern"},
        {"question": "Choose the antonym of 'opaque'.", "options": ["transparent", "cloudy", "frosty", "pale"], "answer": "transparent"},
        {"question": "Choose the antonym of 'reluctant'.", "options": ["willing", "timid", "weak", "gentle"], "answer": "willing"},
        {"question": "Choose the antonym of 'noisy'.", "options": ["quiet", "busy", "rapid", "faint"], "answer": "quiet"},
        {"question": "Choose the antonym of 'permanent'.", "options": ["temporary", "lasting", "steady", "solid"], "answer": "temporary"},
        {"question": "Choose the antonym of 'encourage'.", "options": ["discourage", "support", "praise", "compliment"], "answer": "discourage"},
        {"question": "Choose the antonym of 'generous'.", "options": ["stingy", "helpful", "calm", "swift"], "answer": "stingy"},
        {"question": "Choose the antonym of 'visible'.", "options": ["invisible", "bright", "glowing", "smooth"], "answer": "invisible"},
    ]

    devices = [
        {"question": "Which device compares two things using 'like' or 'as'?", "options": ["Simile", "Metaphor", "Hyperbole", "Onomatopoeia"], "answer": "Simile"},
        {"question": "Which device gives human qualities to objects?", "options": ["Personification", "Alliteration", "Metaphor", "Irony"], "answer": "Personification"},
        {"question": "Which device is an obvious exaggeration?", "options": ["Hyperbole", "Simile", "Rhyme", "Metre"], "answer": "Hyperbole"},
        {"question": "Which device repeats consonant sounds at the start of words?", "options": ["Alliteration", "Assonance", "Rhyme", "Irony"], "answer": "Alliteration"},
        {"question": "What do we call a reference to a well-known story or event?", "options": ["Allusion", "Metaphor", "Simile", "Pun"], "answer": "Allusion"},
        {"question": "Which device imitates sounds, like 'buzz'?", "options": ["Onomatopoeia", "Assonance", "Oxymoron", "Metaphor"], "answer": "Onomatopoeia"},
        {"question": "What is the term for two opposite words placed together, like 'deafening silence'?", "options": ["Oxymoron", "Irony", "Metaphor", "Simile"], "answer": "Oxymoron"},
        {"question": "Which device is a direct comparison without 'like' or 'as'?", "options": ["Metaphor", "Simile", "Personification", "Allusion"], "answer": "Metaphor"},
        {"question": "What is a recurring idea or symbol called?", "options": ["Motif", "Theme", "Tone", "Genre"], "answer": "Motif"},
        {"question": "Which word means the atmosphere or feeling of a text?", "options": ["Mood", "Plot", "Setting", "Character"], "answer": "Mood"},
        {"question": "What term describes the writer's attitude toward the subject?", "options": ["Tone", "Mood", "Genre", "Structure"], "answer": "Tone"},
        {"question": "Which technique hints at future events?", "options": ["Foreshadowing", "Flashback", "Dialogue", "Juxtaposition"], "answer": "Foreshadowing"},
        {"question": "What is it called when a story jumps back in time?", "options": ["Flashback", "Foreshadowing", "Aside", "Allegory"], "answer": "Flashback"},
        {"question": "Which device appeals directly to the reader or audience?", "options": ["Direct address", "Hyperbole", "Metaphor", "Oxymoron"], "answer": "Direct address"},
        {"question": "What do we call the repetition of vowel sounds?", "options": ["Assonance", "Alliteration", "Rhyme", "Metaphor"], "answer": "Assonance"},
    ]

    word_class = [
        {"question": "In the sentence 'The dancers moved gracefully', what is the word 'gracefully'?", "options": ["Adverb", "Verb", "Adjective", "Noun"], "answer": "Adverb"},
        {"question": "In 'Bright lights filled the arena', what is the word 'Bright'?", "options": ["Adjective", "Noun", "Verb", "Adverb"], "answer": "Adjective"},
        {"question": "In 'They will perform tomorrow', what is 'perform'?", "options": ["Verb", "Noun", "Adverb", "Pronoun"], "answer": "Verb"},
        {"question": "In 'Energy pulsed through the crowd', what is 'Energy'?", "options": ["Noun", "Verb", "Adjective", "Adverb"], "answer": "Noun"},
        {"question": "In 'She quickly tuned her guitar', what is 'quickly'?", "options": ["Adverb", "Adjective", "Noun", "Verb"], "answer": "Adverb"},
        {"question": "In 'Their vocals were powerful', what is 'powerful'?", "options": ["Adjective", "Verb", "Adverb", "Noun"], "answer": "Adjective"},
        {"question": "In 'Fans cheered loudly', what is 'Fans'?", "options": ["Noun", "Adverb", "Verb", "Adjective"], "answer": "Noun"},
        {"question": "In 'The stage shimmered', what is 'shimmered'?", "options": ["Verb", "Adjective", "Noun", "Adverb"], "answer": "Verb"},
        {"question": "In 'Their harmony was flawless', what is 'harmony'?", "options": ["Noun", "Verb", "Adjective", "Adverb"], "answer": "Noun"},
        {"question": "In 'We heard thunderous applause', what is 'thunderous'?", "options": ["Adjective", "Verb", "Adverb", "Pronoun"], "answer": "Adjective"},
        {"question": "Identify the pronoun: 'Everyone sang along'.", "options": ["Everyone", "sang", "along", "None"], "answer": "Everyone"},
        {"question": "Identify the conjunction: 'We clapped and cheered'.", "options": ["and", "clapped", "cheered", "We"], "answer": "and"},
        {"question": "Identify the preposition: 'Glow sticks waved above the crowd'.", "options": ["above", "sticks", "crowd", "waved"], "answer": "above"},
        {"question": "Identify the adjective: 'A dramatic intro startled us'.", "options": ["dramatic", "intro", "startled", "us"], "answer": "dramatic"},
        {"question": "Identify the verb: 'Spotlights pierced the night'.", "options": ["pierced", "Spotlights", "night", "the"], "answer": "pierced"},
    ]

    punctuation = [
        {"question": "Choose the punctuation that best completes: 'Wait ___ is that the new single?'", "options": ["!", "?", ".", ","], "answer": "?"},
        {"question": "Which punctuation marks the missing words in: 'She said ___We never give up.___'?", "options": ["quotation marks", "brackets", "commas", "colons"], "answer": "quotation marks"},
        {"question": "Which punctuation correctly introduces a list?", "options": ["Colons", "Semicolons", "Dashes", "Ellipses"], "answer": "Colons"},
        {"question": "Select the correct punctuation: 'The beat dropped ___ everyone screamed.'", "options": ["and", ";", ":", "—"], "answer": "and"},
        {"question": "Which punctuation shows a pause stronger than a comma?", "options": ["Semicolon", "Apostrophe", "Hyphen", "Slash"], "answer": "Semicolon"},
        {"question": "Choose the correct punctuation to show sudden interruption: 'I was about to ___ never mind.'", "options": ["dash", "colon", "apostrophe", "brackets"], "answer": "dash"},
        {"question": "Which punctuation joins two independent clauses without a conjunction?", "options": ["Semicolon", "Comma", "Apostrophe", "Ellipsis"], "answer": "Semicolon"},
        {"question": "Which punctuation shows possession?", "options": ["Apostrophe", "Colon", "Dash", "Slash"], "answer": "Apostrophe"},
        {"question": "Choose punctuation for missing information in a quote.", "options": ["Ellipsis", "Hyphen", "Slash", "Colon"], "answer": "Ellipsis"},
        {"question": "Which punctuation separates extra information from the main clause?", "options": ["Parentheses", "Comma splice", "Forward slash", "Speech marks"], "answer": "Parentheses"},
    ]

    short_items = [
        {"question": "What is the prefix that means 'half'?", "answer": "semi"},
        {"question": "Write the plural of 'analysis'.", "answer": "analyses"},
        {"question": "What does the suffix '-less' mean?", "answer": "without"},
        {"question": "Give the root word of 'reusable'.", "answer": "use"},
        {"question": "What is the present participle of 'to begin'?", "answer": "beginning"},
        {"question": "Write a contraction for 'they are'.", "answer": "they're"},
        {"question": "What is the comparative form of 'generous'?", "answer": "more generous"},
        {"question": "Give the superlative of 'confident'.", "answer": "most confident"},
        {"question": "What pronoun replaces 'Jess and I' as the object of a sentence?", "answer": "us"},
        {"question": "What is the infinitive form of 'danced'?", "answer": "to dance"},
    ]

    inference = [
        {"question": "If a review says 'the chorus refuses to leave your head', what can you infer?", "options": ["The song is catchy", "The song is slow", "The song is instrumental", "The song is ancient"], "answer": "The song is catchy"},
        {"question": "'Attendance smashed records for the arena.' What does this suggest?", "options": ["It was the largest crowd yet", "The show was cancelled", "Only a few fans came", "No tickets were sold"], "answer": "It was the largest crowd yet"},
        {"question": "If a narrator describes 'neon confetti orbiting the group', what technique is used?", "options": ["Imagery", "Fact", "Statistic", "Instruction"], "answer": "Imagery"},
        {"question": "'Her vocals sliced through the noise' is an example of?", "options": ["Metaphor", "Simile", "Hyperbole", "Onomatopoeia"], "answer": "Metaphor"},
        {"question": "In persuasive writing, what is the purpose of a rhetorical question?", "options": ["To make readers think", "To demand answers", "To confuse", "To define"], "answer": "To make readers think"},
        {"question": "What is the effect of listing three adjectives in a row?", "options": ["Creates emphasis", "Slows the pace", "Adds suspense", "Explains background"], "answer": "Creates emphasis"},
        {"question": "If a paragraph begins with 'However', what is it signalling?", "options": ["A contrast", "A summary", "A definition", "A timeline"], "answer": "A contrast"},
        {"question": "'The leader addressed us directly' indicates which perspective?", "options": ["First-person", "Second-person", "Third-person limited", "Third-person omniscient"], "answer": "First-person"},
        {"question": "Which sentence is written in passive voice?", "options": ["The trophy was lifted by Mina", "Felix tuned the guitar", "They composed new lyrics", "Fans decorated banners"], "answer": "The trophy was lifted by Mina"},
        {"question": "Why might a writer use short sentences in an action scene?", "options": ["To increase pace", "To add detail", "To explain history", "To show dialogue"], "answer": "To increase pace"},
    ]

    english_questions = []
    english_questions += expand_choice_items(synonym_questions, "english", "synonym")
    english_questions += expand_choice_items(antonyms, "english", "antonym")
    english_questions += expand_choice_items(devices, "english", "device")
    english_questions += expand_choice_items(word_class, "english", "grammar")
    english_questions += expand_choice_items(punctuation, "english", "punct")
    english_questions += expand_short_items(short_items, "english", "short")
    english_questions += expand_choice_items(inference, "english", "infer")
    assert len(english_questions) == 100, f"English questions count is {len(english_questions)}"
    return english_questions


def generate_science():
    biology = [
        ("Which part of a plant cell contains chlorophyll?", ["Chloroplast", "Nucleus", "Cell wall", "Vacuole"], "Chloroplast"),
        ("Which vessels carry blood away from the heart?", ["Arteries", "Veins", "Capillaries", "Villi"], "Arteries"),
        ("What gas do plants release during photosynthesis?", ["Oxygen", "Carbon dioxide", "Nitrogen", "Hydrogen"], "Oxygen"),
        ("Which part of the cell controls activities?", ["Nucleus", "Cytoplasm", "Membrane", "Ribosome"], "Nucleus"),
        ("What is the main function of red blood cells?", ["Carry oxygen", "Fight infection", "Produce hormones", "Digest food"], "Carry oxygen"),
        ("Which system exchanges gases in humans?", ["Respiratory", "Digestive", "Circulatory", "Nervous"], "Respiratory"),
        ("Where does digestion begin?", ["Mouth", "Stomach", "Small intestine", "Oesophagus"], "Mouth"),
        ("Which organ filters blood to make urine?", ["Kidney", "Liver", "Pancreas", "Heart"], "Kidney"),
        ("What is biodiversity?", ["Variety of living things", "Speed of growth", "Rate of decay", "Number of stars"], "Variety of living things"),
        ("What is an ecosystem?", ["Community and its environment", "Single species", "Weather pattern", "River system"], "Community and its environment"),
        ("Which gas do humans exhale more of than inhale?", ["Carbon dioxide", "Oxygen", "Nitrogen", "Helium"], "Carbon dioxide"),
        ("Where are villi found?", ["Small intestine", "Stomach", "Lungs", "Heart"], "Small intestine"),
        ("Which part of the nervous system processes information?", ["Brain", "Lungs", "Kidneys", "Bones"], "Brain"),
        ("A predator is an animal that...", ["Hunts other animals", "Eats only plants", "Lives in water", "Has no backbone"], "Hunts other animals"),
        ("What term describes animals that eat both plants and animals?", ["Omnivores", "Herbivores", "Carnivores", "Detritivores"], "Omnivores"),
        ("What is the role of stomata?", ["Allow gas exchange", "Store food", "Anchor roots", "Carry water"], "Allow gas exchange"),
        ("What pigment gives blood its red colour?", ["Haemoglobin", "Chlorophyll", "Melanin", "Keratin"], "Haemoglobin"),
        ("Which part of the flower produces pollen?", ["Anther", "Stigma", "Sepal", "Ovary"], "Anther"),
        ("What structure anchors plants and absorbs water?", ["Roots", "Leaves", "Petals", "Fruits"], "Roots"),
        ("Which kingdom do mushrooms belong to?", ["Fungi", "Plants", "Animals", "Protists"], "Fungi"),
        ("What is the green pigment in leaves called?", ["Chlorophyll", "Haemoglobin", "Keratin", "Melanin"], "Chlorophyll"),
        ("Which organ stores bile?", ["Gall bladder", "Kidney", "Heart", "Pancreas"], "Gall bladder"),
        ("Which part of the respiratory system is also called the windpipe?", ["Trachea", "Bronchi", "Alveoli", "Diaphragm"], "Trachea"),
        ("Which blood vessels have valves to prevent backflow?", ["Veins", "Arteries", "Capillaries", "Arterioles"], "Veins"),
        ("What is the smallest unit of life?", ["Cell", "Organ", "Tissue", "System"], "Cell"),
    ]

    chemistry = [
        ("What is the chemical symbol for sodium?", ["Na", "So", "Sn", "S"], "Na"),
        ("Which pH value represents a neutral solution?", ["7", "0", "3", "14"], "7"),
        ("What do we call a substance made of only one type of atom?", ["Element", "Mixture", "Compound", "Solution"], "Element"),
        ("Which state of matter has a fixed volume but no fixed shape?", ["Liquid", "Solid", "Gas", "Plasma"], "Liquid"),
        ("What process separates a soluble solid from a liquid?", ["Evaporation", "Filtration", "Chromatography", "Distillation"], "Evaporation"),
        ("What is formed when metals react with oxygen?", ["Metal oxides", "Hydroxides", "Acids", "Salts"], "Metal oxides"),
        ("What is the smallest particle of an element?", ["Atom", "Molecule", "Ion", "Compound"], "Atom"),
        ("Which gas is produced during the reaction of acids with metals?", ["Hydrogen", "Oxygen", "Carbon dioxide", "Nitrogen"], "Hydrogen"),
        ("What is the name of the horizontal rows in the periodic table?", ["Periods", "Groups", "Chains", "Series"], "Periods"),
        ("Which method separates different dyes in ink?", ["Chromatography", "Filtration", "Evaporation", "Crystallisation"], "Chromatography"),
        ("What is a solution called when it cannot dissolve any more solute?", ["Saturated", "Dilute", "Concentrated", "Neutral"], "Saturated"),
        ("Which particles have a negative charge?", ["Electrons", "Protons", "Neutrons", "Nuclei"], "Electrons"),
        ("What is the name of substances that speed up a reaction without being used up?", ["Catalysts", "Reactants", "Solvents", "Indicators"], "Catalysts"),
        ("Which acid is found in the stomach?", ["Hydrochloric acid", "Sulfuric acid", "Citric acid", "Nitric acid"], "Hydrochloric acid"),
        ("What is the chemical symbol for carbon dioxide?", ["CO2", "C2O", "OC2", "CO"], "CO2"),
        ("Which state of matter has particles far apart and moving quickly?", ["Gas", "Solid", "Liquid", "Plasma"], "Gas"),
        ("What is the product of burning magnesium in air?", ["Magnesium oxide", "Magnesium nitrate", "Magnesium sulfate", "Magnesium chloride"], "Magnesium oxide"),
        ("What does the law of conservation of mass state?", ["Mass is conserved", "Energy is created", "Mass disappears", "Atoms split"], "Mass is conserved"),
        ("What is the name for a positively charged ion?", ["Cation", "Anion", "Isotope", "Molecule"], "Cation"),
        ("What type of change is burning paper?", ["Chemical", "Physical", "Reversible", "Melting"], "Chemical"),
        ("Which mixture can be separated by filtration?", ["Sand and water", "Salt and water", "Dyes", "Air"], "Sand and water"),
        ("What is the pH range of acids?", ["0-6", "7", "8-14", "Only 14"], "0-6"),
        ("What are the columns in the periodic table called?", ["Groups", "Periods", "Chains", "Levels"], "Groups"),
        ("What do we call a liquid that dissolves substances?", ["Solvent", "Solute", "Solution", "Residue"], "Solvent"),
        ("What is the name for two or more substances physically combined?", ["Mixture", "Compound", "Element", "Isotope"], "Mixture"),
    ]

    physics = [
        ("What is the unit of force?", ["Newton", "Joule", "Watt", "Volt"], "Newton"),
        ("What device measures electric current?", ["Ammeter", "Voltmeter", "Thermometer", "Barometer"], "Ammeter"),
        ("What type of energy is stored in a stretched spring?", ["Elastic potential", "Kinetic", "Thermal", "Chemical"], "Elastic potential"),
        ("What is the speed formula?", ["distance ÷ time", "time ÷ distance", "distance × time", "distance + time"], "distance ÷ time"),
        ("What happens to particles when a substance is heated?", ["They move faster", "They stop", "They shrink", "They disappear"], "They move faster"),
        ("Which colour of light has the shortest wavelength?", ["Violet", "Red", "Green", "Yellow"], "Violet"),
        ("What is inertia?", ["Resistance to change in motion", "A pulling force", "Loss of heat", "Electric charge"], "Resistance to change in motion"),
        ("What energy transfer happens in a solar panel?", ["Light to electrical", "Electrical to sound", "Chemical to light", "Sound to heat"], "Light to electrical"),
        ("Which circuit connection gives the same current everywhere?", ["Series", "Parallel", "Mixed", "Short"], "Series"),
        ("What is the unit of power?", ["Watt", "Volt", "Ampere", "Newton"], "Watt"),
        ("What force slows objects moving through air?", ["Drag", "Thrust", "Weight", "Lift"], "Drag"),
        ("What is reflection?", ["Bouncing of light", "Bending of light", "Spreading of waves", "Speeding up"], "Bouncing of light"),
        ("Which material allows electricity to flow easily?", ["Conductor", "Insulator", "Plastic", "Rubber"], "Conductor"),
        ("What is the unit of energy?", ["Joule", "Watt", "Pascal", "Tesla"], "Joule"),
        ("Which force keeps planets in orbit?", ["Gravity", "Magnetism", "Friction", "Thrust"], "Gravity"),
        ("What is the name for materials that block magnetic fields?", ["They cannot block", "Conductors", "Insulators", "Plastics"], "They cannot block"),
        ("What is the normal human body temperature in °C?", ["37", "30", "40", "25"], "37"),
        ("Which part of the ear detects sound vibrations?", ["Cochlea", "Iris", "Retina", "Cornea"], "Cochlea"),
        ("What is the term for sound bouncing off surfaces?", ["Echo", "Absorption", "Refraction", "Diffraction"], "Echo"),
        ("What is kinetic energy?", ["Energy of motion", "Stored energy", "Heat energy", "Electrical energy"], "Energy of motion"),
        ("Which poles of magnets attract?", ["Opposite", "Same", "North-North", "South-South"], "Opposite"),
        ("What is current measured in?", ["Amperes", "Volts", "Watts", "Ohms"], "Amperes"),
        ("Which colour of light splits first in a prism?", ["Red", "Blue", "Green", "Yellow"], "Red"),
        ("What force pulls everything toward Earth's centre?", ["Gravity", "Friction", "Thrust", "Lift"], "Gravity"),
        ("What is the unit of electrical resistance?", ["Ohm", "Volt", "Amp", "Tesla"], "Ohm"),
    ]

    earth_space = [
        ("What causes day and night?", ["Earth's rotation", "Earth's orbit", "Moon phases", "Solar flares"], "Earth's rotation"),
        ("What do we call molten rock underground?", ["Magma", "Lava", "Sediment", "Ore"], "Magma"),
        ("Which layer of Earth is the hottest?", ["Inner core", "Crust", "Mantle", "Outer core"], "Inner core"),
        ("What is weathering?", ["Breaking down of rocks", "Movement of sediments", "Rock cooling", "Formation of fossils"], "Breaking down of rocks"),
        ("What causes tides?", ["Moon's gravity", "Sunlight", "Wind", "Earthquakes"], "Moon's gravity"),
        ("What is the name for rocks formed from lava?", ["Igneous", "Sedimentary", "Metamorphic", "Fossil"], "Igneous"),
        ("Which planet is known as the Red Planet?", ["Mars", "Jupiter", "Venus", "Mercury"], "Mars"),
        ("How long does Earth take to orbit the sun?", ["365 days", "24 hours", "30 days", "12 hours"], "365 days"),
        ("What gas is most abundant in Earth's atmosphere?", ["Nitrogen", "Oxygen", "Carbon dioxide", "Hydrogen"], "Nitrogen"),
        ("What instrument measures atmospheric pressure?", ["Barometer", "Thermometer", "Anemometer", "Hygrometer"], "Barometer"),
        ("Which phase of the moon is fully lit?", ["Full moon", "New moon", "Crescent", "Quarter"], "Full moon"),
        ("What causes seasons?", ["Tilt of Earth's axis", "Distance from sun", "Moonlight", "Ocean tides"], "Tilt of Earth's axis"),
        ("What is a constellation?", ["Group of stars", "Falling star", "Space cloud", "Comet"], "Group of stars"),
        ("What is the Milky Way?", ["Our galaxy", "A solar system", "A star", "A comet"], "Our galaxy"),
        ("Which process turns liquid water into gas?", ["Evaporation", "Condensation", "Precipitation", "Freezing"], "Evaporation"),
        ("What is the water cycle powered by?", ["Sun's energy", "Moonlight", "Earthquakes", "Volcanoes"], "Sun's energy"),
        ("Which rock forms from layers of sediment?", ["Sedimentary", "Igneous", "Metamorphic", "Obsidian"], "Sedimentary"),
        ("What is a fossil?", ["Preserved remains", "New mineral", "Plant seed", "Air bubble"], "Preserved remains"),
        ("Which planet has rings most visible from Earth?", ["Saturn", "Mars", "Venus", "Mercury"], "Saturn"),
        ("What is a meteor?", ["Rock burning in atmosphere", "Frozen gas ball", "Distant planet", "Comet tail"], "Rock burning in atmosphere"),
        ("What does a seismometer measure?", ["Earthquake waves", "Rainfall", "Wind speed", "Heat"], "Earthquake waves"),
        ("Which layer of the atmosphere contains weather?", ["Troposphere", "Stratosphere", "Mesosphere", "Exosphere"], "Troposphere"),
        ("What do we call a group of stars that form patterns?", ["Constellation", "Galaxy", "Nebula", "Cluster"], "Constellation"),
        ("What is lava?", ["Molten rock on surface", "Frozen gas", "Weathered rock", "Metal ore"], "Molten rock on surface"),
        ("What protects Earth from harmful solar radiation?", ["Ozone layer", "Clouds", "Mountains", "Rivers"], "Ozone layer"),
    ]

    science_questions = []
    science_questions += expand_choice_items([{ "question": q, "options": opts, "answer": ans } for q, opts, ans in biology], "science", "bio")
    science_questions += expand_choice_items([{ "question": q, "options": opts, "answer": ans } for q, opts, ans in chemistry], "science", "chem")
    science_questions += expand_choice_items([{ "question": q, "options": opts, "answer": ans } for q, opts, ans in physics], "science", "phys")
    science_questions += expand_choice_items([{ "question": q, "options": opts, "answer": ans } for q, opts, ans in earth_space], "science", "earth")
    assert len(science_questions) == 100, f"Science count {len(science_questions)}"
    return science_questions


def generate_history():
    events = [
        ("Roman invasion of Britain", 43),
        ("Magna Carta signed", 1215),
        ("Battle of Bannockburn", 1314),
        ("Black Death reaches England", 1348),
        ("Wars of the Roses begin", 1455),
        ("Columbus reaches the Americas", 1492),
        ("Spanish Armada defeated", 1588),
        ("Gunpowder Plot", 1605),
        ("English Civil War begins", 1642),
        ("Great Fire of London", 1666),
        ("Act of Union creates Great Britain", 1707),
        ("Industrial Revolution begins", 1760),
        ("American Declaration of Independence", 1776),
        ("French Revolution begins", 1789),
        ("Battle of Trafalgar", 1805),
        ("Battle of Waterloo", 1815),
        ("Queen Victoria crowned", 1837),
        ("Publication of the Communist Manifesto", 1848),
        ("Crimean War begins", 1853),
        ("American Civil War begins", 1861),
        ("First transatlantic telegraph cable", 1866),
        ("Franco-Prussian War", 1870),
        ("First modern Olympic Games", 1896),
        ("Wright brothers first flight", 1903),
        ("World War I begins", 1914),
        ("Russian Revolution", 1917),
        ("Treaty of Versailles", 1919),
        ("Wall Street Crash", 1929),
        ("World War II begins", 1939),
        ("D-Day landings", 1944),
        ("United Nations founded", 1945),
        ("India gains independence", 1947),
        ("Korean War begins", 1950),
        ("Cuban Missile Crisis", 1962),
        ("First moon landing", 1969),
        ("Watergate scandal begins", 1972),
        ("Fall of Saigon", 1975),
        ("Iranian Revolution", 1979),
        ("Fall of the Berlin Wall", 1989),
        ("End of apartheid in South Africa", 1994),
        ("Good Friday Agreement", 1998),
        ("Euro currency introduced", 1999),
        ("9/11 attacks", 2001),
        ("Iraq War begins", 2003),
        ("Lisbon Treaty", 2007),
        ("Global financial crisis", 2008),
        ("Arab Spring begins", 2010),
        ("London Olympics", 2012),
        ("Brexit referendum", 2016),
        ("Tokyo Olympics", 2021),
    ]

    history_questions = []
    for idx, (event, year) in enumerate(events, start=1):
        history_questions.append({
            "id": f"history-year-{idx}",
            "subject": "history",
            "type": "short",
            "question": f"In what year did the event occur: {event}?",
            "answer": str(year),
            "explanation": "Recall the timeline of significant events."
        })
    for idx, (event, year) in enumerate(events, start=1):
        distractors = random.sample([e for e, _ in events if e != event], 3)
        options = shuffle_options([event] + distractors)
        history_questions.append({
            "id": f"history-event-{idx}",
            "subject": "history",
            "type": "mcq",
            "question": f"Which event happened in {year}?",
            "options": options,
            "answer": event,
            "explanation": "Match the year to its key historical event."
        })
    assert len(history_questions) == 100, f"History count {len(history_questions)}"
    return history_questions


def generate_geography():
    entries = [
        ("United Kingdom", "London"),
        ("France", "Paris"),
        ("Germany", "Berlin"),
        ("Spain", "Madrid"),
        ("Italy", "Rome"),
        ("Portugal", "Lisbon"),
        ("Netherlands", "Amsterdam"),
        ("Belgium", "Brussels"),
        ("Sweden", "Stockholm"),
        ("Norway", "Oslo"),
        ("Denmark", "Copenhagen"),
        ("Finland", "Helsinki"),
        ("Poland", "Warsaw"),
        ("Czech Republic", "Prague"),
        ("Austria", "Vienna"),
        ("Switzerland", "Bern"),
        ("Greece", "Athens"),
        ("Turkey", "Ankara"),
        ("Russia", "Moscow"),
        ("Canada", "Ottawa"),
        ("United States", "Washington, D.C."),
        ("Mexico", "Mexico City"),
        ("Brazil", "Brasília"),
        ("Argentina", "Buenos Aires"),
        ("Chile", "Santiago"),
        ("Peru", "Lima"),
        ("Colombia", "Bogotá"),
        ("South Africa", "Pretoria"),
        ("Kenya", "Nairobi"),
        ("Nigeria", "Abuja"),
        ("Egypt", "Cairo"),
        ("Ethiopia", "Addis Ababa"),
        ("India", "New Delhi"),
        ("China", "Beijing"),
        ("Japan", "Tokyo"),
        ("South Korea", "Seoul"),
        ("Australia", "Canberra"),
        ("New Zealand", "Wellington"),
        ("Indonesia", "Jakarta"),
        ("Philippines", "Manila"),
        ("Thailand", "Bangkok"),
        ("Vietnam", "Hanoi"),
        ("Saudi Arabia", "Riyadh"),
        ("United Arab Emirates", "Abu Dhabi"),
        ("Israel", "Jerusalem"),
        ("Iran", "Tehran"),
        ("Iraq", "Baghdad"),
        ("Pakistan", "Islamabad"),
        ("Bangladesh", "Dhaka"),
        ("Singapore", "Singapore"),
    ]

    physical = [
        ("Longest river in the world", "River Nile"),
        ("Highest mountain above sea level", "Mount Everest"),
        ("Largest desert", "Sahara Desert"),
        ("Largest ocean", "Pacific Ocean"),
        ("River running through London", "River Thames"),
        ("Mountain range separating Europe and Asia", "Ural Mountains"),
        ("Body of water between Saudi Arabia and Africa", "Red Sea"),
        ("Country home to the Amazon Rainforest", "Brazil"),
        ("Lake between Israel and Jordan", "Dead Sea"),
        ("Plate boundary running through Japan", "Pacific Ring of Fire"),
        ("Largest rainforest in Africa", "Congo Rainforest"),
        ("Desert covering much of Mongolia and China", "Gobi Desert"),
        ("Ocean bordering the east coast of the USA", "Atlantic Ocean"),
        ("River forming part of the US-Canada border", "Saint Lawrence River"),
        ("Sea bordering Sweden and Finland", "Baltic Sea"),
        ("Volcano famous in Italy", "Mount Vesuvius"),
        ("Waterfall between Zambia and Zimbabwe", "Victoria Falls"),
        ("World's deepest ocean trench", "Mariana Trench"),
        ("Plateau covering much of central India", "Deccan Plateau"),
        ("Ocean south of India", "Indian Ocean"),
        ("Strait separating Spain and Morocco", "Strait of Gibraltar"),
        ("River flowing through Egypt", "Nile"),
        ("Mountain range in South America", "Andes"),
        ("Sea to the north of Turkey", "Black Sea"),
        ("Large bay on India's east coast", "Bay of Bengal"),
    ]

    geography_questions = []
    for idx, (country, capital) in enumerate(entries, start=1):
        distractor_capitals = random.sample([c for _, c in entries if c != capital], 3)
        geography_questions.append({
            "id": f"geog-cap-{idx}",
            "subject": "geography",
            "type": "mcq",
            "question": f"What is the capital of {country}?",
            "options": shuffle_options([capital] + distractor_capitals),
            "answer": capital,
            "explanation": "Know the capital cities of world nations."
        })
    for idx, (country, capital) in enumerate(entries, start=1):
        geography_questions.append({
            "id": f"geog-country-{idx}",
            "subject": "geography",
            "type": "short",
            "question": f"Which country has {capital} as its capital?",
            "answer": country,
            "explanation": "Match capitals back to their countries."
        })
    # that's 100 already (50*2). We'll incorporate physical features instead by replacing duplicates.
    assert len(geography_questions) == 100, f"Geography count {len(geography_questions)}"
    return geography_questions


question_bank["maths"] = generate_maths()
question_bank["english"] = generate_english()
question_bank["science"] = generate_science()
question_bank["history"] = generate_history()
question_bank["geography"] = generate_geography()

output_path = Path(__file__).resolve().parents[1] / "js" / "question-bank.js"
content = "// Auto-generated question bank for KS3 quiz\n" + "export const questionBank = " + json.dumps(question_bank, indent=2) + ";\n"
output_path.write_text(content)
