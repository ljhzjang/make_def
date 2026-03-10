def make_group_sum(df, col1, col2, value_col):
    result = df.groupby([col1, col2])[value_col].sum().reset_index()
    return result



# year_gu = make_group_sum(df, '연도', '자치구명', '인원(명)')


plt.figure(figsize=(10,6))
sns.lineplot(data=year_gu, x='연도', y='인원(명)', hue='자치구명')
plt.show()