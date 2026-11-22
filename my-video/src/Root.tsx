import React from "react";
import { FrameFinder } from "./FrameFinder";
import { MyDayThreeReel } from "./MyDayThreeReel";
import { MyDayTwoReel } from "./MyDayTwoReel";
import { SolveItReel } from "./SolveItReel";
import { DayFourOfflineReel } from "./DayFourOfflineReel";
import { DayFiveLifestyleReel } from "./DayFiveLifestyleReel";
import { BoredLetsPlayReel } from "./BoredLetsPlayReel";
import { SanaFoundationTestReel } from "./sana";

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
      <SanaFoundationTestReel />
    </>
  );
};
