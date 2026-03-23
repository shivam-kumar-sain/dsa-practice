class BasicMath:
    def countAllDigit(self,number:int)->int:
        count=0
        while number>0:
            number=int(number/10)
            count+=1
        return count

    def reverseNumber(self,number:int)->int:
        reverse=0
        sign=1
        if number<0:
            sign=-1
            number=(number*sign)
        while number>0:
            last_digit=number%10
            number=int(number/10)
            reverse=(reverse*10)+last_digit
        if not (-2**31 <= reverse <=2**31-1):
            return 0
        
        return (reverse*sign)
    
    def palindromeNumber(self,number:int)->bool:
        duplicate=number
        reverse=0
        while number>0:
            last_digit=number%10
            number=int(number/10)
            reverse=(reverse*10)+last_digit

        if duplicate==reverse:
            return True
        else:
            return False
        
    def armstrongNumber(self,number:int)->bool:
        if number<0:
            return False
        power=len(str(number))
        duplicate=number
        armstrong=0
        while number>0:
            last_digit=number%10
            armstrong+=(last_digit**power)
            number=int(number/10)
        if duplicate==armstrong:
            return True
        else:
            return False
    def countAllDivisor(self,number:int)->dict:
        # count=0
        # numbers=[]
        # for i in range(1,number+1):
        #     if number%i==0:
        #         count+=1
        #         numbers.append(i)
        numbers=[]
        i=1
        while i*i <= number:
            print(i*i)
            if number%i==0:
                numbers.append(i)
                if i !=number//i:
                    numbers.append(number//i)
            i+=1

        return {"divisorCount":len(numbers),"divisorNumber":sorted(numbers)}
    def checkPrintNumber(self,number:int)->bool:
        if number<=1:
            return False
        count=0
        i=1
        while i*i <= number: 
            if number%i==0:
                count+=1
                if i!=number//i:
                    count+=1
            i+=1
        return count==2
    
    def gcdOfNumber(self,number1:int,number2:int)->int:
        # gcd=1
        # for i in range(1,min(number1,number2)+1):
        #     if number1%i==0 and number2%i==0:
        #         gcd=i
        # return gcd
        while number1>0 and number2>0:
            if number1>number2:
                number1=number1%number2
            else:
                number2=number2%number1
        if number1==0:
            return number2
        else:
            return number1

basic_math_obj=BasicMath()
print(basic_math_obj.countAllDigit(6399))
print(basic_math_obj.reverseNumber(6399029929))
print(basic_math_obj.palindromeNumber(122))
print(basic_math_obj.armstrongNumber(9474))
print(basic_math_obj.countAllDivisor(36))
print(basic_math_obj.checkPrintNumber(7))
print(basic_math_obj.gcdOfNumber(15,20))
