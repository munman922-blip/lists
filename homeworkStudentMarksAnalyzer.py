empty_list=[]
print(empty_list)

marks=[85,94,79,81,90,71]
print("Student Marks",marks)

sample_marks=[10,30,50,65,85]
print("Sample marks are",sample_marks)

print("Number of marks",len((marks)))

print("First mark",  marks)
print("Last mark",marks[-1])

first_three_marks=marks[0:3]
print("First three marks are",first_three_marks)

reversed_marks=marks[::-1]
print("Reversed marks",reversed_marks)

def match_marks(mark_list):
    count=0
    matched_marks=[]

    for mark in mark_list:
        mark_text=str(mark)

        if len(mark_text)>1 and mark_text[0]==mark_text[-1]:
            count+=1
            matched_marks.append(mark)

same_digit_count=match_marks([99,90,81,86,71,76])
print("Number of matching marks",same_digit_count)

total=0

for mark in marks:
    total+=mark

average=total/len(marks)

print("Sum of marks",total)
print("Average of marks",average)

marks.sort

print("Smallest mark is",marks[0])
print("The largest mark is ",marks[-1])


print("")
print("*****************************************STUDENT MARK LISTANALYZER****************************************************************************************************")
print("Marks sorted",marks)
print("Total marks",total)
print("Average marks",average)
print("Lowest mark",marks[0])
print("Highest mark",marks[-1])