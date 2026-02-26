def run():
    global slot_FirstInstallmentStartDate_temp
    global slot_FirstInstallmentStartDate
    global slot_SalaryDate
    global slot_InstallmentDueDays
    global slot_FirstInstallmentStartDate
    global slot_FirstInstallmentStartDate_temp
    from datetime import datetime, timedelta, date
    
    
    def get_first_installment_date(salary_date, installment_days):
        def month_last_date(saldate):
            saldate = datetime.strptime(saldate, "%Y%m%d")
            d = date(saldate.year + int(saldate.month/12), saldate.month%12+1, 1)-timedelta(days=1)
            return d.day
        last_date_of_month = month_last_date(salary_date)
        idate = ""
        salary_date = datetime.strptime(salary_date, "%Y%m%d").date()
        is_sal_month_end = True if salary_date.day == last_date_of_month else False
        print("is_sal_month_end --> ", is_sal_month_end)
        current_date = datetime.today()
        duedate = (current_date + timedelta(days=int(installment_days) - 3)).date()
        print("duedate -- ", duedate)
        print("salary_date --> ", salary_date)
        if int(str(duedate)[-2:]) - int(str(salary_date)[-2:]) > 0:
            print("due date greatr than salary date.... ")
            salary_date = str(salary_date)
            duedate = str(duedate)
            idate = str(duedate[:4]) + "-" + str(duedate)[5:7] + "-" + str(salary_date)[-2:]
        else:
            print("due date lesser than salary date.... ")
            last_month = duedate.replace(day=1) - timedelta(days=1)
            if is_sal_month_end:
                print("sal processed at month end.. ")
                idate = last_month
            else:
                idate = str(last_month)[:7] + "-" + str(salary_date)[-2:]
            print("idate ---> ", idate)
        fdate = (datetime.strptime(str(idate), "%Y-%m-%d") + timedelta(days=3)).date().strftime("%d/%m/%Y")
        return fdate
        
    slot_FirstInstallmentStartDate_temp=get_first_installment_date(slot_SalaryDate,slot_InstallmentDueDays)
    slot_FirstInstallmentStartDate=datetime.strptime(slot_FirstInstallmentStartDate_temp,'%d/%m/%Y').strftime('%Y%m%d')
    print("slot_FirstInstallmentStartDate==>",slot_FirstInstallmentStartDate)
        
    
