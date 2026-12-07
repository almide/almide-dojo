
A project that has an `almide.toml` and writes no `[permissions]` table is granted nothing: printing a line needs `allow = ["IO.stdout"]`. `allow` lists exactly the kinds the program reaches: a kind nothing reaches is refused until it is removed, and a place list is removed with its kind.
