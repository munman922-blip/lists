words=['mum','mat','roar','tight','opthalmoscopes']
count=0
for w in words:
    if (len(w)>2) and (w[0]==w[-1]):
                            count+=1
print(count,"is number of words that start and end with the same letter ")