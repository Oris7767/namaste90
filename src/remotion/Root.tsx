import React from "react";
import { Composition } from "remotion";
import curriculumRaw from "../../content/curriculum_24.json";
import commRaw from "../../content/communication_scenarios.json";
import type { CommunicationScenario, Lesson } from "../types/curriculum";
import {
  LessonLectureVideo,
  VIDEO_DURATION_FRAMES,
  VIDEO_FPS,
} from "./LessonLectureVideo";
import {
  CommunicationVideo,
  COMM_VIDEO_DURATION_FRAMES,
  COMM_VIDEO_FPS,
} from "./CommunicationVideo";

const lessons = curriculumRaw as Lesson[];
const scenarios = commRaw as CommunicationScenario[];

export const RemotionRoot: React.FC = () => {
  return (
    <>
      {lessons.map((lesson) => (
        <Composition
          key={lesson.id}
          id={`Lesson-${lesson.id}`}
          component={LessonLectureVideo as unknown as React.ComponentType<Record<string, unknown>>}
          durationInFrames={VIDEO_DURATION_FRAMES}
          fps={VIDEO_FPS}
          width={1920}
          height={1080}
          defaultProps={{
            lesson,
            showDevanagari: true,
            showRoman: true,
            showVietnamese: true,
            useStaticFile: true,
          }}
        />
      ))}

      {scenarios.map((scenario) => (
        <Composition
          key={scenario.id}
          id={`Comm-${scenario.id}`}
          component={CommunicationVideo as unknown as React.ComponentType<Record<string, unknown>>}
          durationInFrames={COMM_VIDEO_DURATION_FRAMES}
          fps={COMM_VIDEO_FPS}
          width={1920}
          height={1080}
          defaultProps={{
            scenario,
            showDevanagari: true,
            showRoman: true,
            showVietnamese: true,
            useStaticFile: true,
          }}
        />
      ))}
    </>
  );
};
