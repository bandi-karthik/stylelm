def run_active_learning_experiment():
    large = [10 ** i for i in range(0, 5)]
    small = [10 ** i for i in range(-5, 0)]
    print('Large C value range')
    passive_active_learn(large, best_c=True)
    print()
    print('Small C value range')
    passive_active_learn(small, best_c=True)
    c_range = np.linspace(0.1, 1, 20)
    C_value = passive_active_learn(c_range, best_c=True)
    print('Best C obtained is =', C_value)
    passive_active_learn(C_value, best_c=False, type='passive')
    passive_active_learn(C_value, best_c=False, type='active')
    passive_stats = passive_active_learn(C_value, best_c=False, type='passive', stat_average=True)
    passive_stats
    active_stats = passive_active_learn(C_value, best_c=False, type='active', stat_average=True)
    active_stats
    plt.figure(figsize=(10, 6))
    plt.plot(active_stats['samples'], active_stats['average_test_error'], label='active learning')
    plt.plot(passive_stats['samples'], passive_stats['average_test_error'], label='passive leaning')
    plt.ylabel('Test errors')
    plt.xlabel('Data samples')
    plt.legend()
    plt.show()


run_active_learning_experiment()
