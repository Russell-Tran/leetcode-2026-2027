class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        stack = []
        output = [0 for _ in range(len(temperatures))]
        for i, temperature in enumerate(temperatures):
            while stack and temperature > stack[-1][1]: # temperature at the top of the stack
                waiting_i, waiting_temp = stack.pop()
                output[waiting_i] = i - waiting_i
            stack.append((i, temperature))
        return output
                
















"""JUNK
        if len(temperatures) == 1:
            return [0]

        increasing_stack = []
        nonincreasing_stack = []

        # for i in range(1, len(temperatures)):
        #     prev_temp, temp = temperatures[i-1], temperatures[i]

        #     if prev_temp < temp:
        #         increasing_stack.append((temp, i))
        #     else:
        #         nonincreasing_stack.append((temp, i))


        output = [0 for _ in range(len(temperatures))]

        for i in range(len(temperatures)-1):
            temp, next_temp = temperatures[i], temperatures[i+1]
            if temp < next_temp:
                increasing_stack.append((temp, i))
                output[i] = 1
            else:
                nonincreasing_stack.append((temp, i))

        # while increasing_stack and nonincreasing_stack:
        #     while nonincreasing_stack:
        #         temp, i = nonincreasing_stack.pop()
        #         last_incr_temp, j = increasing_stack[-1]
        #         if j > i:
        #             output[i] = j - i 
        #         else:
        #             output[i] = 0 

        
        while increasing_stack and nonincreasing_stack:
            temp, i = nonincreasing_stack.pop()
            while increasing_stack and increasing_stack[-1][0] <= temp:
                increasing_stack.pop()
            if increasing_stack:
                output[i] = increasing_stack[-1][1] - i

                
        return output

"""


"""


stack viz:
69
71
75
74
73

stack viz upside down: -> then this becomes the max stack problem?
73, 75
74, 75
75, 75
71, 71
69, 69 -> assume this is the future-most day

idea: last seen warmth?


idea: traverse from the back of the array -> build a (min, max)-stack that shows ranges of temp in the future


new idea:
maintaining an "increasing weather" stack and a "decreasing weather" stack, plus indices in tuples

"""