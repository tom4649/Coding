# 1986. Minimum Number of Work Sessions to Finish the Tasks

## step1
NP問題の一つ bin packing

https://ja.wikipedia.org/wiki/%E3%83%93%E3%83%B3%E3%83%91%E3%83%83%E3%82%AD%E3%83%B3%E3%82%B0%E5%95%8F%E9%A1%8C

bit dpでとく

functools.cacheを使う場合、引数はhashableである必要がある。setは使えない

hashable -> immutable

計算量は、n=len(tasks), s=sessionTimeとして O(s * n * 2^n)

## step2
AIの助けを借りて改善

dpを変更 -> 計算量 O(n * 2^n)

backtrackのコードでは、num_sessionsの代入があるので、nonlocakを書く必要がある

計算量が O(N!) になるが、枝刈りによってそこまで遅くない
