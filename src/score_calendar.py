import utilities



def awards(calendar):
    score = 0
    score += utilities.count_consecutive_ones(calendar)  # add the count of consecutive ones
    score += utilities.max_group_count(calendar)  # add the count of max group of consecutive ones
    score -= utilities.max_spaces_between_ones(calendar)
    return score

class Task:
    def __init__(self, length, isbreakable):
        self.length = length
        self.isbreakable = isbreakable

def score_calendar(start_time,end_time,input_calendar,output_calendar,new_task):
    score = 0
    for i in range(len(output_calendar)):
        if output_calendar[i] != 0:
            # if i < start_time or i > end_time: # penalize if output is outside the time range
            #     score -= 5
            if  (output_calendar[i] != 1 and input_calendar[i] == 1): # 1 represents immovable slots, so if they where moved, penalize
                score -= 10
    if new_task == None:
        if sorted(input_calendar) != sorted(output_calendar):
            score -= 10
    else:
        if  new_task.isbreakable and max(output_calendar) % 2 == 0:
            score -= 5
            if (max(input_calendar) % 2 == 0 ) and (max(output_calendar) + 2 != max(input_calendar)):
                score -= 5
            elif (max(input_calendar) % 2 == 1 ) and (max(output_calendar) + 1 != max(input_calendar)):
                score -= 5
        if  not new_task.isbreakable and max(output_calendar) % 2 == 1:
            score -= 5
            if (max(input_calendar) % 2 == 0 ) and (max(output_calendar) + 1 != max(input_calendar)):
                score -= 5
            elif (max(input_calendar) % 2 == 1 ) and (max(output_calendar) + 2 != max(input_calendar)):
                score -= 5

        if (output_calendar.count(0) >= input_calendar.count(0)):
            score -= 5
        if (input_calendar.count(max(output_calendar)) != 0):
            score -= 5
        for task in range(1,max(input_calendar)):
            if task in input_calendar:
                if output_calendar.count(task) != input_calendar.count(task):
                    score -= 5
            if task in output_calendar and task not in input_calendar:
                score -= 5
        if(new_task.length != output_calendar.count(max(output_calendar))):
            score -= 5
    highest_odd_value = utilities.highest_odd(output_calendar)
    highest_even_value = utilities.highest_even(output_calendar)
    if highest_even_value != 0:
        for even_num in range(0, highest_even_value + 1, 2):
            if(even_num != 0 and (even_num in output_calendar)): # checking if even numbers only next to each other
                if(utilities.count_groups(output_calendar, even_num) != 1):
                    score -= 5
    if (new_task is not None) and (highest_odd_value != 1): # if the highest task is odd it cant be by itself
        if output_calendar.count(highest_odd_value) == 1:
            score -= 5
        
    score += awards(output_calendar)  # add the awards score

    if awards(input_calendar) < awards(output_calendar):
        score += 10
    return score




# test1 = [0,0,0,2,0,1,1,4,7,7,0,0,0]
# test2 = [0,0,0,2,9,1,1,4,7,7,9,0,0]
# newTask = Task(1, True)
# print(score_calendar(0,12,test1,test2,newTask))