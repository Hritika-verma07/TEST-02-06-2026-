Q1. Yeh code kya print karega? vehicle_count = 10 if vehicle_count > 5: print('Heavy') else: print('Light')

A1. Yeh code "Heavy" print karega, kyunki vehicle_count 10 hai jo 5 se bada hai.

Q2. lane_counts = {'North': 12, 'South': 5} print(lane_counts['South']) — Output kya hoga?

A2. Yeh code 5 print karega, kyunki lane_counts dictionary mein 'South' key ke corresponding value 5 hai.

Q3. for loop se 4 lanes print karna hai. Sahi code kaun sa hai?
    
A3. Sahi code hai: for lane in ['North', 'South', 'East', 'West']: print(lane)

Q4. defaultdict(int) ka kya fayda hai?

A4. defaultdict(int) ka fayda hai ki agar aap kisi key ko access karte hain jo dictionary mein nahi hai, toh wo automatically us key ke liye default
value 0 return karega, instead of raising a KeyError. Yeh counting operations ke liye bahut useful hota hai.

Q5. Yeh function ka output kya hoga? def green_time(count): return 10 + count * 2 print(green_time(5))

A5. Yeh function 20 print karega, kyunki green_time(5) call karne par 10 + 5 * 2 = 10 + 10 = 20 return hoga.

Q6. match-case kab use karna chahiye?

A6. match-case statement tab use karna chahiye jab aapko multiple conditions ke basis par different actions perform karne hain. Yeh switch-case statement 
jaisa hota hai aur code ko zyada readable banata hai, especially jab aapke paas bahut saare cases hote hain. For example, traffic light states (Red, 
Yellow, Green) ke liye match-case ka use karke alag-alag actions define kiye ja sakte hain.

Q7. lanes = ['North', 'South', 'East', 'West'] print(len(lanes)) — kya print hoga?

A7. Yeh code 4 print karega, kyunki lanes list mein 4 elements hain: 'North', 'South', 'East', aur 'West'.

Q8. while loop aur for loop mein kya fark hai?

A8. while loop tab use kiya jata hai jab aapko ek block of code ko tab tak repeat karna hota hai jab tak ek certain condition true hai. 
For example, jab tak traffic light red hai, tab tak cars ko wait karna hoga.

Q9. Yeh code mein kya galat hai? lane_name = 'North' if lane_name = 'North': print('Found!')

A9. Is code mein galat hai ki if statement mein comparison operator (==) ki jagah assignment operator (=) use kiya gaya hai. Sahi code hoga:

Q10. vehicle_counts = {'North':8, 'East':20, 'South':3, 'West':11} busiest = max(vehicle_counts, key=vehicle_counts.get) print(busiest) — Output?

A10. Yeh code "East" print karega, kyunki 'East' lane mein sabse zyada vehicles (20) hain, aur max function vehicle_counts dictionary ke values ko
compare karke

