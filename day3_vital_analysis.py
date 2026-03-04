heart_rate =[72,85,90,60,110]
systolic_bp =[120,135,140,110,150]
Blood_sugar =[90,110,150,80,200]
print("Average heat rate:",sum(heart_rate)/len(heart_rate))
print("systolic_bp:", sum(systolic_bp)/len(systolic_bp))
print("Blood_sugar",sum(Blood_sugar)/len(Blood_sugar))

for i in range (len(heart_rate)):
    if heart_rate[i]>100:
        print("high heart rate Detected:",heart_rate[i])
    if systolic_bp[i]>140:
        print("high bp Detected:",systolic_bp[i])
    if Blood_sugar[i]>140:
        print("high Blood_sugar Detected:",Blood_sugar[i])
                



  
            