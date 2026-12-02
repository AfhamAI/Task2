class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        number_string = ""
        for num in digits:
            number_string = number_string + str(num)
            
        new_number_string = str(int(number_string) + 1)
        
        result = []
        for char in new_number_string:
            result.append(int(char))
            
        return result