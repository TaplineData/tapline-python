# Pump.fun with the Tapline Python SDK

Use the Pump.fun client to read pump.fun's coins, trades, holders, wallets, profiles, callouts, fees, leaderboards, competitions, perps, predictions and card packs on Solana, its EVM chains and Hyperliquid.

[Package guide](../../../README.md) · [Pump.fun API reference](https://tapline.sh/docs?utm_source=python_client&utm_medium=referral&utm_campaign=developer_acquisition&utm_content=pumpfun_readme#/pumpfun)

## Get started

[Create a Tapline account](https://tapline.sh/sign-up?utm_source=python_client&utm_medium=referral&utm_campaign=developer_acquisition&utm_content=pumpfun_readme) and create an API key on the [API keys page](https://tapline.sh/dashboard?tab=api-keys&utm_source=python_client&utm_medium=referral&utm_campaign=developer_acquisition&utm_content=pumpfun_readme).

Install the package and save your key in `TAPLINE_API_KEY`:

```sh
pip install tapline
export TAPLINE_API_KEY="your-api-key"
```

```python
import os

from tapline import SyncTaplineClient

tapline = SyncTaplineClient(api_key=os.environ["TAPLINE_API_KEY"])
```

The async `TaplineClient` accepts the same `api_key=` argument. If you omit it, both clients read `TAPLINE_API_KEY`.

## What you can do

Every method is on `tapline.pumpfun`. Methods priced per N items charge that price for each started block of N.

| Area | Methods | Credits |
| --- | --- | --- |
| Coins | `coin`, `coins`, `coins_batch`, `coin_board`, `trending_coins`, `hot_coin`, `live_coins`, `similar_coins`, `coin_summary`, `coin_pools`, `coin_recommendations`, `major_coins`, `custom_pair_coins`, `quote_assets`, `stocks`, `top_token_mints`, `top_token_mint_chains`, `in_memory_coin`, `approved_creator`, `vanity_check` | 1 each; `coins_batch` 1 per 20 `mints`; `coin_board` 1 per 75 `limit`; `coin_summary`, `coin_recommendations`, `quote_assets`, `stocks`, `top_token_mint_chains` 2; `major_coins`, `custom_pair_coins` 3 |
| Coin trading and holders | `top_trader_trades`, `market_activity`, `market_activity_batch`, `token_holder_count`, `holder_stats`, `coin_holder_pnl`, `mint_positions`, `coin_top_callouts`, `coin_clips`, `clip_counts`, `coin_mayhem_state`, `mayhem_stats` | 1 each; `top_trader_trades` 2; `market_activity_batch` 1 per 20 `mints` |
| Chain data | `chain_candles`, `chain_price_line`, `chain_trades`, `chain_top_holders`, `coin_fee_events`, `pool_stats`, `token_metadata_batch`, `sol_price`, `global_params` | 1 each; `token_metadata_batch` 1 per 20 `addresses` |
| Boards and feeds | `movers_board`, `trending_board`, `home_feed`, `new_callouts_feed`, `new_callouts_count`, `video_feed`, `top_clips`, `clips_batch` | 1 each; `movers_board`, `trending_board` 1 per 80 `limit`; `home_feed` 3; `clips_batch` 1 per 20 `clips` |
| Search | `search_coins`, `search_recent_coins`, `search_quote_facets`, `search_users`, `search_groups`, `resolve_identifiers`, `username_exists` | 1 each; `search_recent_coins`, `search_groups` 2 |
| Calls | `explore_calls`, `explore_calls_stats` | 2 |
| Perps | `perps`, `perps_news`, `perp_price_levels` | `perps` 1 per 75 `limit`; `perps_news` 2 per 100 `limit`; `perp_price_levels` 2 |
| Predictions | `predictions`, `prediction_topics`, `prediction_event` | 2 each; `predictions` 2 per 75 `limit` |
| Callouts | `callout`, `callout_likers`, `callout_quotes`, `callout_replies`, `callout_reposters`, `callout_tailers`, `reply_thread`, `reply_likers`, `reply_reposters` | 1 each; `callout_tailers` 2 |
| Users | `users`, `user`, `users_batch`, `user_overview`, `user_activity`, `user_badges`, `profile_pin`, `user_achievements`, `ban_status`, `user_created_coins`, `user_callouts`, `user_callout_replies`, `user_coin_callout`, `callout_stats`, `callout_leaderboard_stats`, `user_reposts`, `user_trades`, `user_positions`, `user_portfolio`, `portfolio_summary`, `portfolio_value_chart`, `perp_orders`, `perp_trades`, `followers`, `followers_count`, `search_followers`, `following`, `following_count`, `search_following`, `top_profiles`, `verified_profiles` | 1 each; `users_batch` 1 per 20 `addresses`; `user_activity`, `profile_pin`, `user_callouts` 2; `user_badges` 2 per 20 `ids`; `user_trades` 1 per 150 `limit`; `user_positions` 1 per 20 `mints`; `followers`, `following` 1 per 100 `limit`; `verified_profiles` 1 per 20 `ids` |
| Wallets | `wallet_overview`, `wallet_balances`, `wallet_balance_summary`, `wallet_balances_batch`, `wallet_trades`, `wallet_transactions`, `wallet_pnl_batch`, `wallet_token_pnl`, `wallet_replay`, `wallet_screening`, `wallet_cards` | 1 each; `wallet_overview` 1 per 20 `wallets`; `wallet_balances` 1 per 150 `size`; `wallet_balances_batch` 2 per 20 `wallets`; `wallet_pnl_batch` 1 per 20 `mints`; `wallet_replay`, `wallet_cards` 2 |
| Fees and revenue | `creator_fees`, `creator_fees_total`, `creator_unswept_fees`, `shareholder_fees`, `shareholder_fee_series`, `fee_sharing_totals`, `holder_rewards`, `referral_fees`, `swap_fee_rates`, `pump_token_revenue` | 2 each; `creator_fees`, `creator_fees_total`, `shareholder_fees`, `fee_sharing_totals` 1; `holder_rewards` 8 per 250 `limit` |
| Leaderboards and groups | `pnl_leaderboard`, `pnl_leaderboard_positions`, `payouts_leaderboard`, `group_pnl_leaderboard`, `group_members`, `group_members_pnl`, `follow_suggestions`, `onboarding_suggestions` | 1 each; `pnl_leaderboard`, `group_pnl_leaderboard` 2 |
| Competitions and mayhem | `competitions`, `competition`, `competition_highlights`, `competition_entry`, `competition_entry_highlights`, `competition_entry_positions`, `mayhem_overview`, `mayhem_coins`, `mayhem_top_coins`, `mayhem_top_traders`, `mayhem_coin_top_traders` | 1 each; `competition_entry_positions` 2 per 100 `page_size` |
| Bounties | `bounty_tasks`, `bounty_submissions`, `bounty_submission_count`, `bounty_feed_recent`, `bounty_feed_trending`, `bounty_recent_payouts`, `bounty_stats`, `bounty_top_coins`, `bounty_top_earners`, `bounty_top_spenders` | 1 each; `bounty_feed_recent` 1 per 40 `limit`; `bounty_feed_trending` 2 |
| Livestreams | `livestream`, `livestream_history`, `playlist_map` | 1 each; `playlist_map` 1 per 20 `mints` |
| Cards and packs | `card_listings`, `packs`, `pack_machines` | 2 |
| Achievements | `achievement_catalog` | 1 |

## Read a coin and its summary

```python
mint = "GYZ3toP3xAc7xgHfnGBc419ksvtX1w8oP6Tc2bVupump"
coin = tapline.pumpfun.coin(mint)
summary = tapline.pumpfun.coin_summary(mint)
print(coin.name, coin.usd_market_cap)
if summary.summary is not None:
    print(summary.summary.text)
```

## Page through top-trader trades

```python
cursor = None
while True:
    page = tapline.pumpfun.top_trader_trades(mint, limit=100, cursor=cursor)
    for trade in page.trades:
        print(trade.walletAddress, trade.isBuy, trade.amountUsd)
    if page.page is None or page.page.nextCursor is None:
        break
    cursor = page.page.nextCursor
```

Pass `chain="hypercore"` and a perp name such as `"BTC"` to read Hyperliquid perp trades.

## Read the response

- Paged methods take the `cursor`, `nextCursor` or `next` value from the previous page. A malformed cursor fails with 422 and is not charged.
- pump.fun leaves out fields it has no value for, so read optional fields as optional.
- The API retired coin narratives, the raw coin batch and the trade batch; they answer 410 and are not in this client.

## Handle errors and check costs

Failed calls raise the errors described in the [package guide](../../../README.md#handle-errors). Validation errors are not charged.

The [Pump.fun API reference](https://tapline.sh/docs?utm_source=python_client&utm_medium=referral&utm_campaign=developer_acquisition&utm_content=pumpfun_readme#/pumpfun) lists the inputs, response fields, and credit cost for each method.
