from flat import *
for K in ((.002,.004),(.01,.02),(.05,.1),(.15,.3)): 
    flutter([],*K,label=f"lose/weiche Anlenkung {K}"); flutter([],*K,anti=True,label=f"  antisymm. {K}")
weich=[("mix(26000,3000):.0f","mix(26000,3000)*.12:.0f")]
flutter(weich,1,2,label="Gegenprobe: Schale nur 12 % Schubsteifigkeit")
flutter([("mix(26000,3000):.0f","mix(26000,3000)*.04:.0f")],1,2,label="Gegenprobe: 4 %")
flutter([("mix(26000,3000):.0f","mix(26000,3000)*.6:.0f"),("105000)","85000)")],.5,1,label="Vorsichtig: Schub 60 %, Gurt 81 %, weiche Servos")
flutter([("mix(26000,3000):.0f","mix(26000,3000)*.6:.0f"),("105000)","85000)")],.5,1,anti=True,label="  dasselbe antisymm.")
