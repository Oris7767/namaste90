import React from "react";
import { Composition } from "remotion";
import curriculumRaw from "../../content/curriculum_24.json";
import type { Lesson } from "../types/curriculum";
import {
  LessonLectureVideo,
  VIDEO_DURATION_FRAMES,
  VIDEO_FPS,
} from "./LessonLectureVideo";

const lessons = curriculumRaw as Lesson[];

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
    </>
  );
};

