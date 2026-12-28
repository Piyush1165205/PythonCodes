import statistics

def mean(data):
    """Calculate the Mean"""
    return statistics.mean(data)

def median(data):
    """Calculate the Median"""
    return statistics.median(data)

def variance(data):
    """Calculate the Variance"""
    return statistics.pvariance(data)

def standard_deviation(data):
    """Calculate the Standard Deviation"""
    return statistics.pstdev(data)

data = [10, 20, 30, 40, 50]

if len(data) == 0:
    print("Dataset is empty..")
else:
    try:
        print("Mean : ", mean(data))
        print("Median : ", median(data))
        print("Variance : ", variance(data))
        print("Standard Deviation : ",
              standard_deviation(data))
    except (TypeError, ValueError):
        print("Invalid Dataset")