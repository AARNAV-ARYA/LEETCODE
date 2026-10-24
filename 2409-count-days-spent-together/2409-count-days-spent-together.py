class Solution:
    def countDaysTogether(self, arriveAlice: str, leaveAlice: str, arriveBob: str, leaveBob: str) -> int:
        months = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

        def date_no(date):
            month = int(date[:2])
            days = int(date[3:])

            return sum(months[:month-1]) + days


        a_arrive = date_no(arriveAlice)
        b_arrive = date_no(arriveBob)
        a_leave = date_no(leaveAlice)
        b_leave = date_no(leaveBob)

        start = max(a_arrive , b_arrive)
        end = min(a_leave , b_leave)

        return max(0 , end - start +1)




