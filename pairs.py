List=[2, 4, 3, 5, 7, 8, -1]
Target=6
def tar_pairs(list,target):
  seen=set()
  pairs=[]
  for i in list:
    complement=target-i
    if complement in seen:
      pairs.append(sorted((i,complement)))
    seen.add(i)
  return pairs
print(tar_pairs(List,Target))

