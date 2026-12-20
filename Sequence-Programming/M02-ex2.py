seq = 'gcatcacgttatgtcgactctgtgtggcgtctgctggg'
first_start_codon = seq.find('atg')
print('first start codon position is ' , first_start_codon)

frame_number = int(first_start_codon) % 3 + 1 
print('frame number is ' , frame_number)
