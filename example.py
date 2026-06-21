"""
DCF Valuation Model - Usage Example
Chipotle (CMG) Valuation Example
"""

from dcf_valuation_model import valuator_multi_phase, point_estimate_describer

print("=== Chipotle DCF Valuation Example ===\n")
base_case_valuation = valuator_multi_phase(
            risk_free_rate =.038,
            ERP = .05,
            equity_value = 51.016,
            debt_value = 3.887,
            cash_and_non_operating_asset= 1.722,
            unlevered_beta = .9,
            terminal_unlevered_beta = .9,
            year_beta_begins_to_converge_to_terminal_beta = 1,
            current_pretax_cost_of_debt =.06,
            terminal_pretax_cost_of_debt =.055,
            year_cost_of_debt_begins_to_converge_to_terminal_cost_of_debt = 3,
            current_effective_tax_rate = .24,
            marginal_tax_rate =.25,
            year_effective_tax_rate_begin_to_converge_marginal_tax_rate = 1,
             revenue_base = 9.284,
             revenue_growth_rate_cycle1_begin = .11,
             revenue_growth_rate_cycle1_end = .16,
             length_of_cylcle1 = 7,
             revenue_growth_rate_cycle2_begin = .14,
             revenue_growth_rate_cycle2_end = .09,
             length_of_cylcle2=7,
             revenue_growth_rate_cycle3_begin =.07,
             revenue_growth_rate_cycle3_end =.038,
             length_of_cylcle3=7,
            revenue_convergance_periods_cycle1= 1,
            revenue_convergance_periods_cycle2=1,
            revenue_convergance_periods_cycle3=1,
            current_sales_to_capital_ratio = 1.7,
            terminal_sales_to_capital_ratio = 1.4,
            year_sales_to_capital_begins_to_converge_to_terminal_sales_to_capital = 1,
            current_operating_margin = .15,
            terminal_operating_margin = .175,
            year_operating_margin_begins_to_converge_to_terminal_operating_margin = 1,
            additional_return_on_cost_of_capital_in_perpetuity= 0.02,
            asset_liquidation_during_negative_growth=0,
            current_invested_capital = 6.062)
point_estimate_describer(base_case_valuation)

#value of operating assets 44.18 
 #cash and non operating asset 1.72 
 #debt value 3.89 
 #firm value 45.9 
 #Intrinsic Equity value $42.01

	cumWACC	cumCostOfEquity	beta	ERP	projected_after_tax_cost_of_debt	revenueGrowth	revneues	margins	ebit	sales_to_capital_ratio	taxRate	afterTaxOperatingIncome	reinvestment	invested_capital	ROIC	reinvestmentRate	FCFF	projected_FCFF_value	PVFCFF	cum_acceptable_annualized_return_on_equity	cum_expected_annualized_return_on_equity	cum_excess_annualized_return_on_equity	cum_excess_annualized_return_on_equity_realized	excess_annualized_return_on_equity
Year																								
1	1.083	1.086	0.951	0.050	0.045	0.110	10.305	0.150	1.546	1.700	0.240	1.175	0.601	6.663	0.176	0.511	0.574	0.574	0.530	1.086	1.076	0.991	0.991	-0.009
2	1.172	1.178	0.951	0.050	0.045	0.118	11.525	0.151	1.743	1.685	0.240	1.324	0.724	7.386	0.179	0.547	0.600	0.600	0.512	1.178	1.157	0.982	0.982	-0.009
3	1.269	1.279	0.951	0.050	0.045	0.127	12.984	0.152	1.980	1.670	0.241	1.503	0.874	8.261	0.182	0.582	0.629	0.629	0.495	1.279	1.244	0.973	0.973	-0.009
4	1.374	1.389	0.951	0.050	0.045	0.135	14.737	0.154	2.266	1.655	0.241	1.719	1.059	9.320	0.184	0.616	0.660	0.660	0.480	1.389	1.338	0.964	0.964	-0.009
5	1.488	1.508	0.951	0.050	0.045	0.143	16.850	0.155	2.612	1.640	0.242	1.980	1.288	10.608	0.187	0.651	0.692	0.692	0.465	1.508	1.440	0.955	0.955	-0.009
6	1.611	1.637	0.951	0.050	0.044	0.152	19.405	0.156	3.032	1.625	0.242	2.297	1.573	12.180	0.189	0.685	0.724	0.724	0.450	1.637	1.548	0.946	0.946	-0.009
7	1.744	1.777	0.951	0.050	0.044	0.160	22.510	0.158	3.545	1.610	0.243	2.684	1.928	14.109	0.190	0.719	0.755	0.755	0.433	1.777	1.665	0.937	0.937	-0.009
8	1.888	1.929	0.951	0.050	0.044	0.140	25.662	0.159	4.074	1.595	0.243	3.082	1.976	16.085	0.192	0.641	1.106	1.106	0.586	1.929	1.791	0.929	0.929	-0.009
9	2.044	2.094	0.951	0.050	0.044	0.132	29.040	0.160	4.646	1.580	0.244	3.513	2.138	18.223	0.193	0.609	1.374	1.374	0.672	2.094	1.927	0.920	0.920	-0.009
10	2.213	2.273	0.951	0.050	0.044	0.123	32.622	0.161	5.260	1.565	0.244	3.974	2.289	20.512	0.194	0.576	1.686	1.686	0.762	2.273	2.072	0.912	0.912	-0.009
11	2.395	2.467	0.951	0.050	0.043	0.115	36.374	0.162	5.911	1.550	0.245	4.463	2.420	22.932	0.195	0.542	2.042	2.042	0.853	2.467	2.229	0.903	0.903	-0.009
12	2.593	2.679	0.951	0.050	0.043	0.107	40.253	0.164	6.591	1.535	0.245	4.973	2.528	25.460	0.195	0.508	2.446	2.446	0.943	2.679	2.397	0.895	0.895	-0.009
13	2.807	2.908	0.951	0.050	0.043	0.098	44.212	0.165	7.295	1.520	0.246	5.500	2.604	28.064	0.196	0.473	2.896	2.896	1.032	2.908	2.578	0.887	0.887	-0.009
14	3.039	3.157	0.951	0.050	0.043	0.090	48.191	0.166	8.012	1.505	0.246	6.037	2.644	30.708	0.197	0.438	3.393	3.393	1.116	3.157	2.773	0.879	0.879	-0.009
15	3.290	3.427	0.951	0.050	0.042	0.070	51.564	0.167	8.637	1.490	0.247	6.504	2.264	32.972	0.197	0.348	4.240	4.240	1.289	3.427	2.983	0.871	0.871	-0.009
16	3.561	3.720	0.951	0.050	0.042	0.065	54.898	0.169	9.264	1.475	0.247	6.971	2.261	35.232	0.198	0.324	4.711	4.711	1.323	3.720	3.208	0.863	0.863	-0.009
17	3.855	4.038	0.951	0.050	0.042	0.059	58.156	0.170	9.886	1.460	0.248	7.435	2.231	37.463	0.198	0.300	5.204	5.204	1.350	4.038	3.451	0.855	0.855	-0.009
18	4.173	4.384	0.951	0.050	0.042	0.054	61.296	0.171	10.497	1.445	0.248	7.888	2.173	39.637	0.199	0.276	5.715	5.715	1.370	4.384	3.712	0.847	0.847	-0.009
19	4.517	4.759	0.951	0.050	0.042	0.049	64.279	0.172	11.088	1.430	0.249	8.327	2.086	41.723	0.200	0.251	6.241	6.241	1.382	4.759	3.992	0.839	0.839	-0.009
20	4.889	5.166	0.951	0.050	0.041	0.043	67.065	0.174	11.652	1.415	0.249	8.745	1.969	43.691	0.200	0.225	6.777	6.777	1.386	5.166	4.294	0.831	0.831	-0.009
21	5.292	5.608	0.951	0.050	0.041	0.038	69.613	0.175	12.182	1.400	0.250	9.137	1.820	45.512	0.201	0.199	7.316	7.316	1.382	5.608	4.619	0.824	0.824	-0.009
Terminal	0.235	0.267	0.951	0.050	0.041	0.038	72.258	0.175	12.645	1.400	0.250	9.484	3.518	NaN	0.102	0.371	5.966	134.260	25.368	NaN	NaN	NaN	NaN	NaN





df_valuation = monte_carlo_valuator_multi_phase(
    risk_free_rate = ot.Normal(0.038,.002),
    ERP =  ot.Normal(0.05,.001) ,
    equity_value = ot.Triangular(45,51.016,57),
    debt_value = ot.Triangular(3.7,3.887,4),
    unlevered_beta = ot.Triangular(.8,.9,1),
    terminal_unlevered_beta = ot.Triangular(.8,.9,1),
    year_beta_begins_to_converge_to_terminal_beta = ot.Uniform(1,2),
    current_pretax_cost_of_debt = ot.Triangular(.057,.06,.063),
    terminal_pretax_cost_of_debt = ot.Triangular(.052,.055,.058),
    year_cost_of_debt_begins_to_converge_to_terminal_cost_of_debt = ot.Uniform(1,2),
    current_effective_tax_rate = ot.Triangular(.23,.24,.25),
    marginal_tax_rate = ot.Triangular(.23,.25,.27),
    year_effective_tax_rate_begin_to_converge_marginal_tax_rate = ot.Uniform(1,3),
     revenue_base = ot.Triangular(8.8,9.2,9.6),
     revenue_growth_rate_cycle1_begin = ot.Distribution(ot.SciPyDistribution(scipy.stats.skewnorm(-1.5, loc= .132, scale=.033))), ## high growth is priced in already, skewed towards left if there is any surprise, it's most likely bad
     revenue_growth_rate_cycle1_end = ot.Distribution(ot.SciPyDistribution(scipy.stats.skewnorm(-1.4, loc=.18, scale=.037))), ## high growth, skewed towards left if there is any surprise, it's most likely bad
     length_of_cylcle1 = ot.Uniform(6,8),
     revenue_growth_rate_cycle2_begin = ot.Distribution(ot.SciPyDistribution(scipy.stats.skewnorm(-1.2, loc= .15, scale=.033))), ## high growth, skewed towards left if there is any surprise, it's most likely bad
     revenue_growth_rate_cycle2_end = ot.Distribution(ot.SciPyDistribution(scipy.stats.skewnorm(-1, loc= .1, scale=.028))), ## high growth, skewed towards left if there is any surprise, it's most likely bad
     length_of_cylcle2 = ot.Uniform(6,8),
     revenue_growth_rate_cycle3_begin = ot.Distribution(ot.SciPyDistribution(scipy.stats.skewnorm(-.7, loc=.08, scale=.027))), ## high growth, skewed towards left if there is any surprise, it's most likely bad
     revenue_growth_rate_cycle3_end = ot.Normal(0.038,.002),
     length_of_cylcle3 = ot.Uniform(6,8),
    revenue_convergance_periods_cycle1 = ot.Uniform(1,2),
    revenue_convergance_periods_cycle2 = ot.Uniform(1,2),
    revenue_convergance_periods_cycle3 = ot.Uniform(1,2),
    current_sales_to_capital_ratio = ot.Triangular(1.4,1.7,1.9),
    terminal_sales_to_capital_ratio = ot.Triangular(1.2,1.55,1.8),
    year_sales_to_capital_begins_to_converge_to_terminal_sales_to_capital = ot.Uniform(1,3),
    current_operating_margin = ot.Triangular(.145,.15,.155),
    terminal_operating_margin = ot.Triangular(.13,.175,.21),
    year_operating_margin_begins_to_converge_to_terminal_operating_margin = ot.Uniform(1,3),
    additional_return_on_cost_of_capital_in_perpetuity = ot.Triangular(0.0,0.02,0.035),
    cash_and_non_operating_asset = ot.Uniform(1.6,1.8),
    asset_liquidation_during_negative_growth = ot.Uniform(0,0.000000001),
    current_invested_capital = ot.Uniform(5.8,6.2),
    sample_size= 6000,
    list_of_correlation_between_variables=[#### Intuitive / common sense  correlations
                                           ['revenue_growth_rate_cycle3_end','risk_free_rate',.95],
                                           ['revenue_growth_rate_cycle3_end','terminal_pretax_cost_of_debt',.9],
                                           ['terminal_pretax_cost_of_debt','risk_free_rate',.9],
                                           ### valuation specific correlation
                                           ['unlevered_beta','terminal_unlevered_beta',.85],
                                           ['additional_return_on_cost_of_capital_in_perpetuity','terminal_sales_to_capital_ratio',0.25],
                                           ['additional_return_on_cost_of_capital_in_perpetuity','terminal_operating_margin',.5],
                                           ['terminal_sales_to_capital_ratio','terminal_operating_margin',.3],
                                           ]
                                           )
#Scenario Generation Complete (6000, 36)

Monte Carlo Output

# @title
valuation_describer(df_valuation,
                    sharesOutstanding=.027589800)



              percentiles	equity_value	current_market_cap	current_price_per_share	equity_value_per_share	Price/Value	  PNL
0	                0	            16.508	         50.998	            1,848.427	            598.334	               3.089	 -0.676
1	                10	          29.616	         50.998	            1,848.427	            1,073.435	             1.722	 -0.419
2	                20	          32.388	         50.998	            1,848.427	            1,173.908	             1.575	 -0.365
3	                30	          34.593	         50.998	            1,848.427	            1,253.817	             1.474	 -0.322
4	                40	          36.474	         50.998	            1,848.427	            1,322.023	             1.398	 -0.285
5	                50	          38.444	         50.998	            1,848.427	            1,393.403	             1.327	 -0.246
6	                60	          40.623	         50.998	            1,848.427	            1,472.393	             1.255	 -0.203
7	                70	          42.899	         50.998	            1,848.427            	1,554.887	             1.189	 -0.159
8	                80	          45.766	         50.998	            1,848.427            	1,658.792            	 1.114	 -0.103
9	                90	          49.713	         50.998	            1,848.427            	1,801.850              1.026	 -0.025
10	              100	          80.440	         50.998	            1,848.427	            2,915.557	             0.634	  0.577
