def tree_to_code(tree, feature_names):
	tree_ = tree.tree_
	feature_name = [
		feature_names[i] if i != _tree.TREE_UNDEFINED else "undefined!"
		for i in tree_.feature
	]
	def recurse(node, depth):
		indent = "  " * depth
		if tree_.feature[node] != _tree.TREE_UNDEFINED:
			name = feature_name[node]
			threshold = tree_.threshold[node]
			print("{}if {} <= {}:".format(indent, name, threshold))
			recurse(tree_.children_left[node], depth + 1)
			print("{}else:  # if {} > {}".format(indent, name, threshold))
			recurse(tree_.children_right[node], depth + 1)
		else:
			print("{}return {}".format(indent, tree_.value[node]))

	recurse(0, 1)

tree_to_code(tree_model,features.columns)

# req performing : need a big tree, set of alpha values , cross validate to find the best alpha, and use on the full data and get the tree.

df.head()

x = df.iloc[:,:6]
y = df.iloc[:,8:9]

# using the above build tree_model where the gini has become 0, whic means the regions splits got stopped when they are pure.

prune = tree_model.cost_complexity_pruning_path(x,y)

alpha_values = prune.ccp_alphas
