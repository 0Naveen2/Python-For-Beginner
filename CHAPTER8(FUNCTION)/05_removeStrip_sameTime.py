def rem(l,word):
    n=[]
    for item in l:
      if not(item == word):
        n.append(item.strip(word))
    return n
    #   l.remove(word)

l=["naveen","deepak","aman","navani","na"]
print(rem(l,"na"))
