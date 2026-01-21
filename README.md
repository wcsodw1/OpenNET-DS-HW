

# Slot Game Reel Configuration – Data Scientist Homework

# 拉霸遊戲轉輪配置設計（資料科學作業）

---

## Problem Overview

## 問題說明

The objective of this task is to design a slot game reel configuration that satisfies a target RTP (Return to Player) of 0.95 and a minimum win rate of 55%, based on a fixed 3×3 game board, predefined winning patterns, and symbol multipliers.

本作業的目標是在固定的 3×3 遊戲盤面、指定的中獎圖形以及符號倍率條件下，設計一組拉霸轉輪配置，使其同時滿足 RTP 為 0.95，且中獎率不低於 55%。

---

## Assumptions

## 設計假設

* Reels are allowed to have different lengths and non-uniform symbol distributions.

* Multiple winning patterns may occur within the same spin.

* RTP is evaluated as a long-term expected value over a large number of spins.

* 轉輪長度可以不同，符號分布不必均勻。

* 單次轉動可能同時觸發多個中獎圖形。

* RTP 以長期大量轉動下的期望值進行評估。

These assumptions align with common practices in slot game design and allow practical control over both expected return and player experience.

上述假設符合實際拉霸遊戲的設計方式，並有助於在期望報酬與玩家體感之間進行調整。

---

## Design Approach

## 設計思路

To achieve a win rate above 55%, symbols with lower multipliers are assigned higher frequencies across the reels. This increases the likelihood of small but frequent wins.

為了確保中獎率超過 55%，在轉輪中提高低倍率符號的出現頻率，藉此提升小額中獎的發生機率。

Symbols with higher multipliers, as well as the full 3×3 winning pattern, are assigned much lower probabilities. This limits the contribution of large payouts and helps control the overall RTP.

高倍率符號以及全盤中獎圖形的出現機率則被刻意降低，以避免過高的期望報酬。

Uneven reel lengths and symbol distributions are used as tuning parameters to balance these two objectives.

透過不等長轉輪與不均勻符號分布，作為調整中獎率與 RTP 的控制手段。

---

## Example Reel Configuration

## 範例轉輪配置

The following is an example of a possible reel configuration. Lower-multiplier symbols appear more frequently, while higher-multiplier symbols are relatively rare.

以下為一組可能的轉輪配置範例，其中低倍率符號出現頻率較高，高倍率符號相對稀少。

Reel 1: [0, 0, 0, 0, 1, 1, 2, 3]
Reel 2: [0, 0, 0, 1, 1, 2, 3, 4]
Reel 3: [0, 0, 1, 1, 2, 3, 4]

---

## Expected Outcome

## 預期行為

Most winning spins are expected to come from the four 2×2 winning patterns and involve low-multiplier symbols, resulting in a relatively high hit rate.

多數中獎情況來自四種 2×2 圖形，且通常對應低倍率符號，因此能維持較高的中獎率。

High payouts mainly come from rare occurrences of high-multiplier symbols or the full 3×3 pattern, contributing to the tail of the payout distribution.

較大的獎金則主要來自高倍率符號或全盤中獎圖形的少量出現，形成報酬分布的尾端。

Over a large number of spins, the expected return converges toward the target RTP.

在大量轉動下，整體期望報酬將趨近於設定的 RTP 目標值。

---

## Validation

## 驗證方式

In practice, RTP and win rate can be validated through Monte Carlo simulation by running a large number of spins and measuring empirical payout and hit rate.

在實務上，可透過 Monte Carlo 模擬大量轉動次數，實際計算中獎率與平均回報，以驗證設計是否符合需求。


---

## Winning Conditions

## 中獎條件定義

A spin is considered a winning spin if it satisfies at least one of the five predefined winning patterns specified in the problem description.

單次轉動若符合題目中定義的五種中獎圖形之一，即視為中獎。

For patterns 4.1 to 4.4, a winning pattern is formed when all four cells in the corresponding 2×2 position contain the same symbol.

對於圖形 4.1 至 4.4，只要對應位置的 2×2 區塊內四個格子皆為相同符號，即構成一次中獎。

For pattern 4.5, a winning pattern is formed when all nine cells in the 3×3 board contain the same symbol.

對於圖形 4.5，當整個 3×3 盤面九個格子皆為相同符號時，即構成全盤中獎。

If multiple winning patterns occur in a single spin, each pattern is evaluated independently according to the payout rules.

若單次轉動同時符合多個中獎圖形，則各中獎圖形將依照規則分別計算獎金。
