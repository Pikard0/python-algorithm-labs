i=0
sp=[0]*51
sp1 = [0] * 2000
while 0 in sp:
    i+=1
    q=0

    for i1 in range(1,int(i**0.5)+1):
        if i%i1==0:
            q+=1
    if q<=50:
        if sp[q]==0:
            print(sp)
            sp[q]=i
            for i1 in range(1, int(i ** 0.5) + 1):
                if i % i1 == 0:
                    if i1<=2000:
                        sp1[i1]+=1
                    if i//i1<=2000:
                        sp1[i//i1]+=1
            print(sp1)