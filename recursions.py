class Recursions:
    def infinite_recursion(self,num):
        num+=1
        print(num)
        self.infinite_recursion(num)

    def name_print_n_time(self, num, count=0):
        if count >= num:
            return
        
        print("Shivam", "count:", count)
        self.name_print_n_time(num, count + 1)

    def one_to_n(self,num,count=1):
        if count>num:
            return
        print(count)
        self.one_to_n(num,count+1)
    
    def n_to_one(self,num,count=1):
        if count>num:
            return
        self.n_to_one(num,count+1)
        print(count)
    
    def sum_n_first_num(self,num):
        if num==0:
            return 0
        print(num)
        return num+self.sum_n_first_num(num-1)
    
    def factorial(self,num):
        if num==0:
            return 1
        return num*self.factorial(num-1)
    
    def reverse_arry(self,arr,i=0):
        if i>len(arr)//2:
            return  arr
        arr[i],arr[len(arr)-i-1]=arr[len(arr)-i-1],arr[i]
        return self.reverse_arry(arr,i+1)
    
    def check_string_palidrome(self,string,i=0):
        if i>len(string)/2:
            return True
        if string[i]!=string[len(string)-i-1]:
            return False
        return self.check_string_palidrome(string=string,i=i+1)
        

    
recursion_obj=Recursions()
# recursion_obj.infinite_recursion(1)
# recursion_obj.name_print_n_time(10)
# recursion_obj.one_to_n(10)
# recursion_obj.n_to_one(10)
# print(recursion_obj.sum_n_first_num(10))
# print(recursion_obj.factorial(5))
# print(recursion_obj.reverse_arry(arr=[6,3,4,5]))
print(recursion_obj.check_string_palidrome(string="shivsm"))
