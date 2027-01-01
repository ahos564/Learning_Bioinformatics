with (open('rosalind_iprb.txt') as f):
    numofzygosity = f.read().strip().split()
    domHomo, domHet, recHomo = float(numofzygosity[0]),float(numofzygosity[1]),float(numofzygosity[2])
    totalPop = domHomo+domHet+recHomo
    # recProb = ((recHomo/totalPop)*((recHomo-1)/(totalPop-1)))+((recHomo/totalPop)*(domHet/(totalPop-1))*.5)+((domHet/totalPop)*((domHet-1)/(totalPop-1))*.25)+((domHet/totalPop)*(recHomo/(totalPop-1))*.5)
    recProb = (recHomo * (recHomo - 1) + recHomo * domHet + 0.25 * domHet * (domHet - 1))/ (totalPop * (totalPop - 1))
    print(1-recProb)
