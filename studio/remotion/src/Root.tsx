import React from "react";
import { FrameFinder } from "./FrameFinder";
import { MyDayThreeReel } from "./MyDayThreeReel";
import { MyDayTwoReel } from "./MyDayTwoReel";
import { SolveItReel } from "./SolveItReel";
import { DayFourOfflineReel } from "./DayFourOfflineReel";
import { DayFiveLifestyleReel } from "./DayFiveLifestyleReel";
import { BoredLetsPlayReel } from "./BoredLetsPlayReel";
import { BpbGrowthDay01Reel } from "./BpbGrowthDay01Reel";
import { BpbGrowthDay02Reel } from "./BpbGrowthDay02Reel";
import { BpbGrowthDay03Reel } from "./BpbGrowthDay03Reel";
import { BpbGrowthDay04Reel } from "./BpbGrowthDay04Reel";
import { BpbGrowthDay05Reel } from "./BpbGrowthDay05Reel";
import { BpbGrowthDay06Reel } from "./BpbGrowthDay06Reel";
import { BpbGrowthDay07Reel } from "./BpbGrowthDay07Reel";
import { BpbGrowthDay08Reel } from "./BpbGrowthDay08Reel";
import { BpbGrowthDay09Reel } from "./BpbGrowthDay09Reel";
import { BpbGrowthDay10Reel } from "./BpbGrowthDay10Reel";
import {
  SanaFoundationTestReel,
  SanaRainBooksBedReel,
  SanaRainBooksBedReelClean,
} from "./sana";
import { FridayRevealCountdown } from "./FridayRevealCountdown";
import { JamaatiPostLaunchDay01Compositions } from "./jamaati/JamaatiPostLaunchDay01";
import { JamaatiPostLaunchDay02Compositions } from "./jamaati/JamaatiPostLaunchDay02";
import { JamaatiPostLaunchDay03Compositions } from "./jamaati/JamaatiPostLaunchDay03";
import { JamaatiPostLaunchDay03V2Compositions } from "./jamaati/JamaatiPostLaunchDay03V2";
import { JamaatiPostLaunchDay08Compositions } from "./jamaati/JamaatiPostLaunchDay08";
import { TutorialDemo60s } from "./tutorial/TutorialDemo60s";
import { JwtAuthTutorialCompositions } from "./tutorial/compositions/JwtAuthTutorial";
import { DbIndexingTutorialCompositions } from "./tutorial/compositions/DbIndexingTutorial";
import { CacheStrategiesTutorialCompositions } from "./tutorial/compositions/CacheStrategiesTutorial";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <FrameFinder />
      <MyDayTwoReel />
      <MyDayThreeReel />
      <SolveItReel />
      <DayFourOfflineReel />
      <DayFiveLifestyleReel />
      <BoredLetsPlayReel />
      <BpbGrowthDay01Reel />
      <BpbGrowthDay02Reel />
      <BpbGrowthDay03Reel />
      <BpbGrowthDay04Reel />
      <BpbGrowthDay05Reel />
      <BpbGrowthDay06Reel />
      <BpbGrowthDay07Reel />
      <BpbGrowthDay08Reel />
      <BpbGrowthDay09Reel />
      <BpbGrowthDay10Reel />
      <SanaFoundationTestReel />
      <SanaRainBooksBedReel />
      <SanaRainBooksBedReelClean />
      <FridayRevealCountdown />
      <JamaatiPostLaunchDay01Compositions />
      <JamaatiPostLaunchDay02Compositions />
      <JamaatiPostLaunchDay03Compositions />
      <JamaatiPostLaunchDay03V2Compositions />
      <JamaatiPostLaunchDay08Compositions />
      <TutorialDemo60s />
      <JwtAuthTutorialCompositions />
      <DbIndexingTutorialCompositions />
      <CacheStrategiesTutorialCompositions />
    </>
  );
};
