# I still need to fix teh  random shuffle thing with the dictionaries 
# How do i work with the dictionaries as lists

questions={
    'Question 1': {
        'data' : 'What is the capital of France',
        'options' : ('A. Berlin','B. Madrin', 'C. Paris', 'D. Rome' ),
        'answer': 'C'
    },
    'Question 2': {
        'data': 'Which planet is known as the red planet?',
        'options': ('A. Earth', 'B. Mars', 'C. Jupiter', 'D. Saturn'),
        'answer': 'B',
    },
    'Question 3':{
        'data' : 'What is the largest ocean on Earth?',
        'options':('A. Atlanatic', 'B. Indian', 'C. Arctic', 'D. Pacific'),
        'answer' : 'D'
    }
}  


while True:
    score = 0

    

    for quiz_questions, question_number in questions.items():
     
        print(quiz_questions)
        print(question_number['data'])

        
        for option in question_number['options']:
            print(option)

        your_answer = input("Answer: ").upper()
        if your_answer == question_number['answer'] :
            print("Correct!") 
            score += 1
            
        else:
            print(f"Wrong! The answer is :{question_number['answer']} ")    
    print(f"The final score is {score}" )     

        
