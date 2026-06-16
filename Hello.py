def ask(question,correct_answer):
    user_answer = input(question)
    if user_answer.strip().lower() == correct_answer.lower():
        print("Correct! ✅")
        return 1
    else:
        print(f"Wrong! the answer was {correct_answer}. ❌")
        return 0
print("🏴‍☠️ WELCOME TO ANIME QUIZ! 🏴‍☠️")
print("Answer each question and lets see your power level!")
print()
score = 0


score = score + ask("Who is captain of the straw hat pirates ? " , "Luffy")
score = score + ask("In bleach who is the captain of squard 6 ? ", "Byakuya")
score = score + ask("Who is the sensie of team 7 ? " , "Kakashi hatake")
score = score + ask("What fox demon is sealed inside naruto ? " , "kurama")

print()
print(f"Quiz over! You scored {score} out of 4")

if score == 4:
    print("🫡 perfect shot you are legend !!!")
elif score >= 2:
    print("🤔 not bad you need to watch more !!!")
else:
    print("Time to rewatch somme classic")