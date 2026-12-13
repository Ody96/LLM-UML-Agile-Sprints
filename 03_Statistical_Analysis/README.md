# Statistical analysis

`Dataset/Realresults_Corrected.sav` is the retained analysis dataset (72 cases). `SPSS_Results/` contains the saved SPSS output. `Python_Scripts/` contains the prior verifier and the fresh execution log. The verifier is specific to the archived SAV format and uses numpy, pandas and scipy. Run from this folder: `python Python_Scripts/verify_statistical_results.py Dataset/Realresults_Corrected.sav`. The paper interprets inference as exploratory, particularly for dependent Update chains. NRE quality scores are missing, not zero.
