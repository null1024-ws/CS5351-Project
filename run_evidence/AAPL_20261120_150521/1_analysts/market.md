# AAPL — Technical Analysis Report (as of 2024-03-28)

**Verified snapshot (source of truth):** Close **169.502**, Open 169.769, High 170.243, Low 168.543, Volume 65,672,700. All indicator values below are the latest verified rows for 2024-03-28. No conflicts between the stock-data feed and the verified snapshot were observed (e.g., 2024-03-28 close is 169.502 in both).

## 1. Indicator selection & rationale

This is a **corrective, trend-transitioning tape**: price has fallen from ~197 highs (2023-12-14 close 195.575; intraday peak 197.066 that day) into a multi-month distribution range, with the 10-EMA now *below* both the 50- and 200-SMAs. That regime calls for a blend of (a) trend structure, (b) momentum timing, (c) volatility for risk sizing, and (d) volume-weighted confirmation — with deliberate avoidance of redundant pairs.

| Chosen indicator | Why it fits this context | Redundancy avoided |
|---|---|---|
| **close_10_ema** (170.527) | Fast read on whether the short-term bounce has any traction | — |
| **close_50_sma** (179.111) | The key medium-term ceiling; currently the controlling downtrend resistance level | Not paired with another medium MA |
| **close_200_sma** (181.035) | Long-term benchmark; defines whether this is a bull-market pullback or a trend break | Distinct horizon from 50-SMA, so kept |
| **macd / macds / macdh** | Momentum regime shift; histogram has just flipped positive→timing signal | No StochRSI used (avoids momentum duplication with RSI) |
| **rsi** (42.456) | Confirms momentum is *weak but not washed out*; oversold spike already mean-reverted | Single momentum oscillator |
| **atr** (3.430) | Volatility is expanding vs. late-Feb (~2.92–3.01) → drives stop width & size | — |
| **vwma** (170.815) | Volume-weighted fair value; confirms whether sellers or buyers control | No OBV/other volume tool (avoids duplication) |

Bollinger bands were examined in the snapshot (boll 170.704, UB 176.267, LB 165.141) and are discussed below but not counted separately since Bollinger middle ≈ 20-SMA overlaps with the EMA/SMA cluster.

## 2. Trend structure — a textbook bearish stack, but with a twist

- **Full bearish moving-average stack**: 10-EMA **170.527** < 50-SMA **179.111** < 200-SMA **181.035**. Price (169.502) sits *below all three*.
- **The 50/200 relationship is the critical nuance**: the 50-SMA (179.111) is already *below* the 200-SMA (181.035) — i.e., a **death-cross configuration** is in place on the medium vs. long horizon. The gap has been *widening*: on 2024-02-15 the 50-SMA was 187.675 vs. 200-SMA 180.819 (**+6.86 above**); by 2024-03-28 the 50-SMA is **1.92 below** the 200-SMA. That is the 50-SMA collapsing ~8.6 points in six weeks while the 200-SMA stayed essentially flat (180.819 → 181.035), a signature of a *fast, price-driven trend break* rather than a slow rolling-over.
- **The twist — short-term stabilization**: The 10-EMA (**170.527**) is *above* price but has stopped falling as sharply, and VWMA (**170.815**) sits just above both the close and the 10-EMA. Price is no longer being pushed away from the short-term mean — the late-March action (167.05 low close on 2024-03-07; 176.61 high close on 2024-03-20; 169.502 now) is a **choppy base-building range of roughly 167–177**, not a fresh leg down.
- **Where the base sits**: price is **inside the lower half of the Bollinger channel** (boll 170.704; LB 165.141; UB 176.267). The close of 169.502 sits just *below* the 20-period basis — mild negative bias, not an extreme.

## 3. Momentum — a genuine (if fragile) improvement

- **MACD cross just occurred**: MACD **-2.411** crossed *above* its signal **-2.726** on the histogram. The histogram turned positive on **2024-03-18 (+0.162** after -0.057 on 2024-03-15) and has stayed positive through 2024-03-28 (**+0.315**), peaking at **+0.839 on 2024-03-20**. This is the first bullish MACD crossover since early February.
- **But the cross is low-quality**: both MACD and signal remain **deeply negative** (-2.4 / -2.7). The *level* is still a bear-market momentum reading; only the *direction* has improved. The histogram has already contracted from +0.839 (03-20) to +0.315 (03-28) as price fell back from 176.61 → 169.50, so **the crossover is losing energy, not accelerating** — a classic "impulse bounce exhausting inside a downtrend."
- **RSI tells the same story**: it bottomed at **22.2 on 2024-03-07** (deeply oversold), rebounded to **52.5 on 2024-03-20**, and has since slipped back to **42.456**. It is now mid-zone — **no longer oversold, not overbought**. This is important: the "easy" mean-reversion trade off the oversold extreme has already been harvested; RSI at 42 gives the stock room to fall *without* immediately triggering a fresh oversold bounce.

## 4. Volume & participation

- **VWMA 170.815 > Close 169.502 > 10-EMA 170.527.** Price is trading *below* the volume-weighted average — a bearish tell that recent *selling* has been done at higher-than-average volume. 
- The VWMA has *declined steadily* all March (186.40 on 02-12 → 170.82 on 03-28), confirming that the heavy volume in the February decline was distribution, not accumulation.
- **Capitulation-style volume prints** confirm seller urgency: **2024-03-05 sold 95.1M shares (close 168.158, -3%)**; 2024-03-04 sold 81.5M (173.08). By contrast, the March bounce happened on *lighter* volume (e.g., 2024-03-19 rally 55.2M, 2024-03-20 53.4M) — **buyers are not showing equivalent conviction**. The single exception is **2024-03-21: 106.2M shares with a close of 169.393 (−1.57 from 176.609 the prior day)** — a high-volume *down* day, reinforcing the distribution read.

## 5. Volatility & risk framing

- **ATR 3.430** (~2.0% of price). ATR bottomed near **2.92–3.01** in late February and has risen, confirming **volatility expansion** accompanying the March slide. It has eased modestly from a recent high of 3.692 (2024-03-21) → 3.430 now — consistent with the range-tightening.
- **Bollinger channel width**: 176.267 − 165.141 = **11.13 wide**, well-contained. Price in the lower half means downside momentum bias, but no squeeze breakout is imminent.

## 6. Actionable interpretation & levels

| Scenario | Trigger & evidence | Implication |
|---|---|---|
| **Bearish continuation (base case lean)** | Close back below **165.14** (Bollinger LB) with volume > 70M | Break of the lower band = fresh leg down; the March base has failed. Next defensive level is undefined by tools (only levels quantified are ATR-derived). |
| **Neutral chop (current state)** | Price trapped **167–177** (March range: 167.05 close low 03-07 → 176.61 close high 03-20) | Range trade; fade extremes; no trend edge. RSI 42 / MACD crossover weakening supports this. |
| **Bullish reversal confirmation** | Reclaim **170.5–171.0** (10-EMA 170.527 + VWMA 170.815, reinforced by boll 170.704) *on expanding volume*, then clear **176.27** (Bollinger UB) | Short-term trend flip. Real trend repair only begins above the 50-SMA **179.11**, then 200-SMA **181.04**. |
| **Key resistance** | **179.11 (50-SMA)** / **181.04 (200-SMA)** | Anything between 171 and 179 remains *inside the downtrend's sell zone*; rallies there are suspect until volume-backed. |

**Risk sizing:** Using ATR 3.430, a 1.5×ATR stop ≈ **5.15** below entry; a 2×ATR ≈ **6.86**. For a long off 169.50, a structural stop below ~163–164 (Bollinger LB minus a fraction of ATR) aligns with granting the trade room while capping risk near 4%.

**The honest tension in the data:** momentum (MACD histogram positive, RSI recovered off 22) says "bounce in progress," while trend (full bearish MA stack + death-cross configuration widening) and volume-weighted price (VWMA above price; heavy-volume down days) say "downtrend intact." The correct read is **bear-market rebound inside an intact downtrend**, currently exhausting. This argues against chasing longs at 169.5 and toward **patience for either (a) a defined high-volume reclaim above 176–179 or (b) a retest toward 165 with a fresh oversold reset for tactical longs**.

## 7. Summary table

| Dimension | Indicator | Value (2024-03-28) | Signal |
|---|---|---|---|
| Short-term trend | close_10_ema | 170.527 | Above price → mild bearish |
| Medium trend | close_50_sma | 179.111 | 8.6-pt decline since 02-15 → bearish |
| Long trend | close_200_sma | 181.035 | Flat; 50<200 = death-cross config → bearish |
| Momentum regime | macd / macds / macdh | -2.411 / -2.726 / +0.315 | Bullish cross *but* deeply negative & losing steam |
| Oscillator | rsi | 42.456 | Neutral-weak; off 22 oversold low, no edge |
| Volatility | atr | 3.430 | Expanding vs. late Feb → wider stops, smaller size |
| Volume trend | vwma | 170.815 | Above price → sellers in control |
| Range | boll / UB / LB | 170.704 / 176.267 / 165.141 | Price lower-half; range 165–176 |
| **Net bias** | — | — | **Bearish-lean chop; bounce exhausting** |