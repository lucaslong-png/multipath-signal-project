Note: this file is not polished, for now it is just used to document all noteworthy findings

-At noise SD around equal to signal range, wiener filter is around an order of magnitude more effective than the inverse filter and BGD
-At noise SD > 10% of range, Wiener filter achieves best accuracy at zero pad lengths less than or equal to the signal length. Error from setting the zero pad length to the signal length averages to less than 10% greater than the minimum error in that interval. The exact error depends on the signal length itself.
-Inverse filter has interesting behavior for zero pad lengths. It seems to scale with delay size, and it is consistently hitting certain values for minimum error for large delays and scales. More testing needs to be done on this, but in terms of signal reconstruction, error from setting the zero pad length to the signal length averages to around 1% greater than the minimum error.
-inverse filter and bgd have very similar errors, and comparing one reconstruction to the other gives a relatively small mean squared difference
-bgd converges very quickly, up to 3 decimal places with 100 iterations and up to 10 with 1000