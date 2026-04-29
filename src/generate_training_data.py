import random
from score_calendar import score_calendar

def training_data():
    print("Generating Training Data")
    event_input_data = []
    start_time_data = []
    end_time_data = []
    label_data = []
    # new_task_info_data = []
    # for start_time in range(0, 25):  # start_time from 3 to 24
    #     for end_time in range(25, 49):  # end_time from 25 to 21
    start_time = 0
    end_time = 21

    # 10 iterations
    for outer_loop_counter in range(10):
        print(outer_loop_counter*1000)
        # 1000 iterations
        for inner_loop_counter in range(1000):
            current_calendar = [0] * 21  # initialize calendar with 21 slots
            # change = False
            pleaseChange = False
            max_index_number = random.randint(3, 18)
            current_max = 1
            used_odds = []

            # Loop through 0 - 21
            for slot in range(start_time, end_time):
                # choice = random.randint(0, 4)
                # if choice == 0:
                #     current_calendar[index] = 0
                # else:
                #     current_calendar[index] = random.randint(0, 19)

                # 'current_calendar' represents a list of integers with 21 elements, all initialized to 0
                # 'index' represents a position inside 'current_calendar'
                # 'current_max' represents ?
                # 'max_index_number' represents ?
                # 'pleaseChange' represents ?
                # 'used_odds' is a list of integers that represents:  The odd numbers that have been used so far to (each odd number represents a breakable task)
                # 'choice' represents a random number that is never outside of the range 0-5

                # current_max starts at 1
                # max_index_number starts as random int between 3, 18 inclusive
                if (current_max >= max_index_number):
                    break
                else:
                    if pleaseChange:
                        if  len(used_odds) == 0:
                            choice = random.randint(1, 4)
                        else:
                            choice = random.randint(1, 5)
                    else:
                        if len(used_odds) == 0:
                            choice = random.randint(0, 4)
                        else:
                            choice = random.randint(0, 5)
                    match choice:
                        case 0:                         
                            current_calendar[slot] = current_max # Just slot to current_max
                        case 1:
                            current_calendar[slot] = 1 # Set slot in current_calendar to 1
                            if current_max % 2 == 0:    # if current_max is even, then CHANGE on next slot
                                pleaseChange = True
                        case 2:
                            current_calendar[slot] = 0 # Set slot in current_calendar to 0
                            if current_max % 2 == 0:    # if current_max is even, then CHANGE on next slot
                                pleaseChange = True
                        case 3:
                            current_max += 1                        # Increment current_max by 1
                            current_calendar[slot] = current_max   # Set slot in calendar to current_max
                            pleaseChange = False                    # Do not CHANGE on next slot
                            if current_max % 2 == 1:                # if current_max is odd, then add it to list of used_odds
                                used_odds.append(current_max)
                        case 4:
                            current_max += 2                        # Increment current_max by 2
                            current_calendar[slot] = current_max   # Set slot in calendar to current_max
                            pleaseChange = False                    # Do not CHANGE on next slot
                            if current_max % 2 == 1:                # if current_max is odd, then add it to list of used_odds
                                used_odds.append(current_max)
                        case 5:
                            random_odd = random.choice(used_odds)   # Pick a random existing value from used_odds
                            current_calendar[slot] = random_odd    # Set slot in calendar to the random selection 
                            if(current_calendar.count(random_odd) > 6): # If this is the 7th slot filled with that number, then remove it from the used_odds list 
                                used_odds.remove(random_odd)
                            if current_max % 2 == 0:                # if current_max is even then CHANGE on the next slot
                                pleaseChange = True

            # *** Calendar is complete, add it to "features" list ***
            event_input_data.append(current_calendar)
            # print(str(current_calendar)+" :Input \n")
            start_time_data.append(start_time)
            end_time_data.append(end_time)


            # *** Now start working on "labels" list ***
            output_calendar = [0] * 21
            # output_calendar = current_calendar.copy()
            other_nums = []
            indexes = []

            # Copy over all of the 1s from the 'current_calendar' to the 'output_calendar'
            # For slots that are non-1, add those values to 'other_nums' list, and add those indexes to 'indexes' list
            for one in range(start_time,end_time):
                if current_calendar[one] == 1:
                    output_calendar[one] = 1
                else:
                    other_nums.append(current_calendar[one])
                    indexes.append(one)
            # reset= output_calendar.copy()
            # other_nums_reset = other_nums.copy()
            # indexes_reset = indexes.copy()
            best_score = -1000
            best_calendar = current_calendar.copy()

            # Iterate 42 times, choose the best calendar of the 42 random choices
            for another_loop_counter in range(21*2):
                random.shuffle(indexes)
                random.shuffle(other_nums)
                for index in range(len(indexes)):
                    output_calendar[indexes[index]] = other_nums[index]

                score = score_calendar(start_time, end_time, current_calendar, output_calendar, None)
                if score > best_score:
                    best_score = score
                    best_calendar = output_calendar.copy()
                # output_calendar = reset.copy()
                # other_nums = other_nums_reset.copy()
                # indexes = indexes_reset.copy()

            # *** best_calendar is now the proper label for the current_calendar ***
            label_data.append(best_calendar)
            # print(str(best_calendar)+" :Output \n")

            # for i in range(21*2):
                # sublist = output_calendar[start_time:end_time]
                # random.shuffle(sublist)
                # output_calendar[start_time:end_time] = sublist


                # random.shuffle(output_calendar)
                # score = score_calendar(start_time, end_time, current_calendar, output_calendar, None)
                # if score > best_score:
                #     best_score = score
                #     best_calendar = output_calendar.copy()
            # label_data.append(best_calendar)
            # print(str(best_calendar)+" Output: \n")
            # new_task_info_data.append([0, 0])  # No new task in this case


            # for w in range(1):
            #     for task_length in range(1,5):
            #         output_calendar = current_calendar.copy()
            #         sublist = output_calendar[start_time:end_time]
            #         best_score = -1000
            #         best_calendar = current_calendar.copy()
            #         random_task = Task(task_length,w == 1)
            #         added_elements = 0
            #         zeros = find_zero_indices(sublist)
            #         for t in range(task_length):
            #             if max(sublist) % 2 == 0:
            #                 sublist[zeros[t]] = max(sublist) + 2
            #             else:
            #                 sublist[zeros[t]] = max(sublist) + 1
            #             added_elements +=1
            #         k = 0 
            #         l = 0
            #         while (task_length != added_elements):
            #             if(end_time <= 21 - added_elements):
            #                 sublist.append(max(sublist) + 1)
            #                 k += 1
            #                 added_elements += 1
            #             else:
            #                 sublist.insert(0,max(sublist) + 1)
            #                 l += 1
            #                 added_elements += 1
            #         for i in range(21*2):
            #             random.shuffle(sublist)
            #             output_calendar[start_time-l:end_time+k] = sublist
            #             score = score_calendar(start_time, end_time, current_calendar, output_calendar,random_task)
            #             if score > best_score:
            #                 best_score = score
            #                 best_calendar = output_calendar.copy()
            #         label_data.append(best_calendar)
            #         new_task_info_data.append([task_length, w]) 
            #         event_input_data.append(current_calendar)
            #         start_time_data.append(start_time)
            #         end_time_data.append(end_time)


            # print("Best score:", best_score)
            # print(str(len(label_data))+"/600000")
    print("Size of feature/label data set:")
    print(len(event_input_data))
    # print(len(start_time_data))
    # print(len(end_time_data))
    # print(len(label_data))
    print("First feature and label")
    # print(start_time_data[0])
    # print(end_time_data[0])
    print(event_input_data[0])
    print(label_data[0])      
    print("Second feature and label")
    # print(start_time_data[1])
    # print(end_time_data[1])
    print(event_input_data[1])
    print(label_data[1])      
    print("Third feature and label")
    # print(start_time_data[2])
    # print(end_time_data[2])
    print(event_input_data[2])
    print(label_data[2])      

    return event_input_data, label_data