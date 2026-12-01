import React from "react";
import { FrameFinder } from "./FrameFinder";
import { MyDayThreeReel } from "./MyDayThreeReel";
import { MyDayTwoReel } from "./MyDayTwoReel";
import { SolveItReel } from "./SolveItReel";
import { DayFourOfflineReel } from "./DayFourOfflineReel";
import { DayFiveLifestyleReel } from "./DayFiveLifestyleReel";
import { BoredLetsPlayReel } from "./BoredLetsPlayReel";
import { BpbGrowthDay01Reel } from "./BpbGrowthDay01Reel";
import {
  SanaFoundationTestReel,
  SanaRainBooksBedReel,
  SanaRainBooksBedReelClean,
} from "./sana";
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
      <SanaFoundationTestReel />
      <SanaRainBooksBedReel />
      <SanaRainBooksBedReelClean />
      <TutorialDemo60s />
      <JwtAuthTutorialCompositions />
      <DbIndexingTutorialCompositions />
      <CacheStrategiesTutorialCompositions />
    </>
  );
};
