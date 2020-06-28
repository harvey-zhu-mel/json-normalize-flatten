from datetime import datetime


def to_csv(pets_male, pets_female, ):
    output_file = r"pets-{}.txt".format(datetime.now().strftime('%Y-%m-%d-%H-%M-%S.%f'))
    pets_male.to_csv(output_file, header=True, index=True, sep=' ', mode='a')
    pets_female.to_csv(output_file, header=True, index=True, sep=' ', mode='a')