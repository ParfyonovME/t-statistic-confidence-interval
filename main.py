from scipy import stats


def calculate_t_ci(n, sd, xmean, cl=0.90):
    """
    calculate the t-test statistic confidence interval for
    :param n: Sample size
    :param sd: Standard deviation
    :param xmean: Mean
    :param cl: Confidence level
    :return: f-string with confidence interval
    """
    se = sd / (n ** 0.5) #margin of error
    alpha = (1 - cl) / 2
    t_critical = stats.t.ppf(1 - alpha, n - 1) # conservative estimate of df
    return (f"{cl*100:.0f}% confidence interval: {xmean} +- {t_critical*se:.4f} "
            f"<-> [{xmean-t_critical*se:.4f}, {xmean+t_critical*se:.4f}]")


###########
#Example
###########
confindence_level = 0.90
sample_size = 16
mean = 14.5
standard_deviation = 4.6
print(calculate_t_ci(sample_size, standard_deviation, mean, confindence_level))