#!/usr/bin/python

import sys

def gethelp():
    print "{0} [loan amount] [annual interest rate] [year duration] [extra]".format(sys.argv[0])
    sys.exit()

if len(sys.argv) < 4:
    gethelp()

loan = float(sys.argv[1])
rate = float(sys.argv[2])
dur  = int(sys.argv[3])
if len(sys.argv) >= 5:
    extra = float(sys.argv[4])
else:
    extra = 100.0

m_rate = rate/12
m_dur = dur*12
m_rate_dur = (1 + m_rate)**m_dur

monthly_payment = loan*(m_rate*m_rate_dur)/(m_rate_dur - 1)
total_amount_paid = monthly_payment*m_dur
reg_mort_ins = total_amount_paid-loan
print "Monthly payment on this loan will be ${0}.".format(round(monthly_payment, 2))

print "If you pay this entire loan, you'll pay ${0}!".format(round(total_amount_paid),2)
print "That's ${0} in interest alone!".format(round(reg_mort_ins,2))

loan_left = loan
m = 0
this_mort_ins = 0.0
while loan_left > 0:
    year = m / 12
    interest = m_rate*loan_left
    principal = min(monthly_payment - interest + extra, loan_left)

    #print "Year {3}, month #{0}:\tPrincipal - ${1}, Interest: ${2}".format(m%12+1, principal, interest, year+1)

    this_mort_ins += interest
    loan_left -= principal
    m += 1

print "If you pay ${0} extra on your mortgage every month, you'll pay ${1} in interest total.".format(extra, round(this_mort_ins,2))
print "That's a savings of ${0}, and you'll pay it off {1} years faster!".format(round(reg_mort_ins-this_mort_ins, 2), round((m_dur-m)/12.0,2))
