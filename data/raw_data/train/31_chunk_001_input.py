import numpy as np
import pandas as pd
import copy
import seaborn as sns
import matplotlib.pyplot as plt
import warnings


def load_activity_datasets():
    datasets = ['bending1', 'bending2', 'cycling', 'lying', 'sitting', 'standing', 'walking']
    bending2_dataset4 = pd.read_csv('../data/AReM/bending2/dataset4.csv', skiprows=3, header=1)
    bending2_dataset4.head()
    bending2_dataset4_df = pd.read_csv('../data/AReM/bending2/dataset4.csv', skiprows=3, header=1)
    bending2_dataset4 = copy.deepcopy(bending2_dataset4_df)
    bending2_dataset4.dropna(inplace=True)
    for i in range(len(bending2_dataset4_df)):
        a = bending2_dataset4_df['# Columns: time'].loc[i].rstrip().split(' ')
        b = [float(i) for i in a]
        bending2_dataset4.loc[len(bending2_dataset4)] = b
    bending2_dataset4.shape
    training_sets = []
    testing_sets = []
    AERM_test = pd.DataFrame(columns=bending2_dataset4.columns)
    AERM_train = pd.DataFrame(columns=bending2_dataset4.columns)
    AERM_test.dropna(axis=1, how='all', inplace=True)
    AERM_train.dropna(axis=1, how='all', inplace=True)
    print('Individual Test and Train Dataset names')
    print()
    for dataset in datasets:
        sample_df = pd.read_csv('../data/AReM/' + dataset + '/' + 'dataset1' + '.csv', skiprows=3, header=1, nrows=1)
        dummy_test = sample_df
        dummy_train = sample_df
        files = 0
        if dataset == 'bending1':
            files = 7
        elif dataset == 'bending2':
            files = 6
        else:
            files = 15
        for file_count in range(1, files + 1):
            current_row = []
            if dataset == 'bending2' and file_count == 4:
                current_df = bending2_dataset4
            else:
                current_df = pd.read_csv('../data/AReM/' + dataset + '/' + 'dataset' + str(file_count) + '.csv', skiprows=3, header=1, usecols=[0, 1, 2, 3, 4, 5, 6])
            if dataset in ('bending1', 'bending2') and file_count in (1, 2):
                dummy_test = pd.concat([dummy_test, current_df], axis=0, ignore_index=True)
            elif dataset in ('bending1', 'bending2') and file_count not in (1, 2):
                dummy_train = pd.concat([dummy_train, current_df], axis=0, ignore_index=True)
            elif dataset in datasets[2:] and file_count in (1, 2, 3):
                dummy_test = pd.concat([dummy_test, current_df], axis=0, ignore_index=True)
            else:
                dummy_train = pd.concat([dummy_train, current_df], axis=0, ignore_index=True)
        dummy_test.drop(index=0, inplace=True)
        dummy_train.drop(index=0, inplace=True)
        dummy_test.reset_index(drop=True, inplace=True)
        dummy_train.reset_index(drop=True, inplace=True)
        print([dataset + '_test', dataset + '_train'])
        globals()[dataset + '_test'] = copy.deepcopy(dummy_test)
        globals()[dataset + '_train'] = copy.deepcopy(dummy_train)
        training_sets.append(dataset + '_train')
        testing_sets.append(dataset + '_test')
        AERM_test = pd.concat([AERM_test, dummy_test], axis=0, ignore_index=True)
        AERM_train = pd.concat([AERM_train, dummy_train], axis=0, ignore_index=True)
    print()
    print('Full Test and train datasets')
    print()
    print(['AERM_test', 'AERM_train'])
    print()


load_activity_datasets()
