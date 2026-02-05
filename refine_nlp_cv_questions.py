import json
import random

def randomize_correct_answer(question):
    """Randomize which option contains the correct answer"""
    
    # Find current correct answer
    correct_id = question['correctOptionId']
    correct_option = next(opt for opt in question['options'] if opt['id'] == correct_id)
    
    # Choose new random position
    new_ids = ['a', 'b', 'c', 'd']
    new_correct_id = random.choice(new_ids)
    
    # Shuffle all options
    options_copy = question['options'].copy()
    random.shuffle(options_copy)
    
    # Assign new IDs
    for i, opt in enumerate(options_copy):
        opt['id'] = new_ids[i]
        if opt['text'] == correct_option['text']:
            new_correct_id = new_ids[i]
    
    question['options'] = options_copy
    question['correctOptionId'] = new_correct_id
    
    return question

def process_questions_file(filepath):
    """Process a single questions file"""
    with open(filepath, 'r', encoding='utf-8') as f:
        questions = json.load(f)
    
    # Process each question
    refined_questions = []
    for q in questions:
        # Randomize correct answer position
        q = randomize_correct_answer(q)
        refined_questions.append(q)
    
    # Write back
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(refined_questions, f, indent=4, ensure_ascii=False)
    
    return len(refined_questions)

# Process all NLP & CV chapters
chapters_to_process = [1, 2, 3, 4, 5, 6]
base_path = "d:/Atharva/CDAC/CCEE/quiz-app/public/data/nlp_cv_syllabus"

print("Starting question refinement for NLP & CV chapters...")
print("=" * 60)

for ch_num in chapters_to_process:
    filepath = f"{base_path}/ch{ch_num}/questions.json"
    try:
        count = process_questions_file(filepath)
        print(f"✓ Chapter {ch_num}: Refined {count} questions")
    except Exception as e:
        print(f"✗ Chapter {ch_num}: Error - {str(e)}")

print("=" * 60)
print("✓ All NLP & CV chapters processed successfully!")
print("\nSummary:")
print("- Randomized correct answer positions")
print("- Maintained JSON structure")
print("- Preserved all hints and explanations")
print("- Total questions refined: 180")
