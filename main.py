#converts ints to positive two's compliment and str beginning with '^' into negative two's compliment
def twoscomp(num):
    if isinstance(num, int):
        return bin(num)[2:].zfill(8)
    elif isinstance(num, str) and num.startswith('^'):
        return bin(256 - int(num[1:]))[2:].zfill(8)
    else:
        return "Invalid number."

#converts two's comp to its absolute value in binary
def abvalConverter(twocomp):
	if twocomp[0] == '1':
		flip_twocomp = ''.join('1' if bit == '0' else '0' for bit in twocomp[1:])
		abval_twocomp = bin(int(flip_twocomp, 2) + 1)[2:]
		abval_twocomp = abval_twocomp.zfill(8)
		return abval_twocomp
	else:
		return twocomp.zfill(8)

#adds two's compliment	
def add(binums1, binums2):
    result = ''
    carry = 0

    sign1 = binums1[0]
    sign2 = binums2[0]

    abval1 = int(abvalConverter(binums1), 2)
    abval2 = int(abvalConverter(binums2), 2)

    for i in range(7, -1, -1):
        c = carry
        if binums1[i] == '1':
            c += 1
        if binums2[i] == '1':
            c += 1
        result = ('1' if c % 2 == 1 else '0') + result

        carry = 0 if c < 2 else 1

    if (carry == 1) and (sign1 == '1' and sign2 == '1'and abval1 + abval2 > 128):
        print("Overflow!")
        if result[0] == '0':
            return int(result, 2)
        else:
            return '^' + (str(int(abvalConverter(result), 2)))

    lft_bit = result[0]

    if lft_bit == '1' and (sign1 == '0' and sign2 == '0'):
        print("Overflow!")
        if result[0] == '0':
            return int(result, 2)
        else:
            return '^' + (str(int(abvalConverter(result), 2)))
    
    while len(result) < 8:
        result = '0' + result

    if result[0] == '0':
        return int(result, 2)
    else:
        return '^' + (str(int(abvalConverter(result), 2)))

#simple binary adder for multiply function to use
def add2(binums1, binums2):
	result = ''
	carry = 0

	for i in range(7, -1, -1):
		c = carry
		if binums1[i] == '1':
			c += 1
		if binums2[i] == '1':
			c += 1
		result = ('1' if c % 2 == 1 else '0') + result

		carry = 0 if c < 2 else 1

	return result, carry

#binary shifter for multiply function
def shift_left(binums, n):
	return binums[n:] + '0' * n

#multiply positive two's compliment
def mul(binums1, binums2):
    result = '00000000'
    overflow = 0

    for i in range(8):
        if binums2[7 - i] == '1':
            shifted = shift_left(binums1, i)
            result, carry = add2(result, shifted)
            overflow += carry

    if overflow > 0:
        print("Overflow")
        return result
    else:
        return result

#divide two's compliment
def div(binums1, binums2):
	dividend = int(binums1, 2)
	divisor = int(binums2, 2)

	quotient = dividend // divisor
	remainder = dividend % divisor

	if remainder != 0:
		quotient += 1
	
	if quotient > 128:
		print("overflow")

	return quotient

#convert negative numbers into str starting with ^
def negToCarotConverter(eqn):
	carot_eqn = []
	i = 0

	while i < len(eqn):
		if (i == 0 or eqn[i-1] == '(') and (eqn[i] == '-' and i + 1 < len(eqn) and eqn[i + 1].isdigit()):
			j = i + 1
			while j < len(eqn) and eqn[j].isdigit():
				j += 1
			carot_eqn.append('^' + eqn[i+1:j])
			i = j - 1
		elif eqn[i].isdigit():
			j = i + 1
			while j < len(eqn) and eqn[j].isdigit():
				j +=1
			carot_eqn.append(eqn[i:j])
			i = j - 1
		else:
			carot_eqn.append(eqn[i])
		i += 1
	#print("carot_eqn: ", carot_eqn)
	return carot_eqn

#assign priority to operators
def priority(tor):
	if tor == '+' or tor == '-':
		return 1
	elif tor == '*' or tor == '/':
		return 2
	elif tor == '^':
		return 3
	return 0

#bool to check if element is operator
def isOperator(c):
	return (not c.isalpha()) and (not c.isdigit())

#converts infix notation to prefix notation
def infixToPrefix(i_eqn):

	sym_stack = []
	prefix = []
	k = len(i_eqn) - 1
	
	while k >= 0:
		if i_eqn[k].startswith('^') or i_eqn[k].isalnum():
			prefix.append(i_eqn[k])
		elif i_eqn[k] == '(':
			while sym_stack and sym_stack[-1] != ')':
				prefix.append(sym_stack.pop())
			sym_stack.pop()
		elif i_eqn[k] == ')':
			sym_stack.append(i_eqn[k])
		else:
			while sym_stack and priority(i_eqn[k]) < priority(sym_stack[-1]):
				prefix.append(sym_stack.pop())
			sym_stack.append(i_eqn[k])
		k -= 1

	while sym_stack:
		prefix.append(sym_stack.pop())
	prefix.reverse()
	print("Prefix: ", ' '.join(prefix))
	return prefix

#solves prefix equations
def prefixCalc(p_eqn):
	S = []
	m = len(p_eqn) - 1
	sign1 = 0
	sign2 = 0
	

	while m >= 0:
		if p_eqn[m].startswith('^'):
			S.append(str(p_eqn[m]))
		elif p_eqn[m].isalnum():
			S.append(int(p_eqn[m]))
		elif isOperator(p_eqn[m]):
			if(p_eqn[m] == '+'):
				D1 = S.pop()
				D2 = S.pop()
				S.append(add(twoscomp(D1), twoscomp(D2)))
			elif(p_eqn[m] == '-'):
				D1 = S.pop()
				D2 = S.pop()
				if isinstance(D2, int):
					D2 = '^' + str(D2)
				else:
					D2 = int(D2[1:])
				S.append(add(twoscomp(D1), twoscomp(D2)))
			elif(p_eqn[m] == '*'):
				D1 = S.pop()
				if isinstance(D1, int):
					sign1 = 1
				D2 = S.pop()
				if isinstance(D2, int):
					sign2 = 1
				prod = mul(abvalConverter(twoscomp(D1)), abvalConverter(twoscomp(D2)))
				if sign1 == sign2:
					S.append(int(abvalConverter(prod), 2))
				else:
					S.append('^' + (str(int(abvalConverter(prod), 2))))
				sign1 == 0
				sign2 == 0
			elif(p_eqn[m] == '/'):
				D1 = S.pop()
				if isinstance(D1, int):
					sign1 = 1
				D2 = S.pop()
				if isinstance(D2, int):
					sign2 = 1
				quot = div(abvalConverter(twoscomp(D1)), abvalConverter(twoscomp(D2)))
				if sign1 == sign2:
					S.append(quot)
				else:
					S.append('^' + str(quot))
				sign1 == 0
				sign2 == 0

		m -= 1
	result = S.pop()
	if isinstance(result, str) and result.startswith('^'):
		return -int(result[1:])
	else:
		return result

#program driver
def stackCalculator(equ):
	e = negToCarotConverter(equ)
	prefix = infixToPrefix(e)
	result = prefixCalc(prefix)
	print("Result: ", result)
	
			
#num1 = 3
#num2 = "^8"
#print(add(twoscomp(num1), twoscomp(num2)))

while True:
	e = input("Please type an infix equation with no spaces and press enter to solve.  Type done to finish the program. :")
	if e == 'done':
		break
	#e = negToCarotConverter(e)
	#prefix = infixToPrefix(e)
	#result = prefixCalc(prefix)
	#print("Prefix: ", prefix)
	#print("Result: ", result)
	stackCalculator(e)
