# a= 5<4>3>2>1
# print(a)

# a={1,6,9,0,-1,-2}
# print(a)
# print(type(a))

# a={1,2,3,'set',4,5,6}
# b=set(a)
# # 
# print(b)

# c=set("aabbccdd")
# print(c)

# days=set(['mon','tue','wed','thus','fri','sat','sun'])
# # for mon in days:
# print(days[2])

A={1,2,3,4,5,6}
B={40,76,89,30}
a_u_b = A | B
print(a_u_b)

A={1,2,3,4,5,6,8}
B={4,6,8,30}
a_i_b = A & B
print(a_i_b)

A={1,2,3,4,5,6}
B={4,6,89,30}
diff=A-B
print(diff)

