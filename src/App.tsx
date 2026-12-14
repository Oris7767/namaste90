import React from "react";
import { BrowserRouter, Navigate, Route, Routes } from "react-router-dom";
import { ProgressProvider } from "./context/ProgressContext";
import { AppShell } from "./components/AppShell";
import { HomePage } from "./pages/HomePage";
import { DashboardPage } from "./pages/DashboardPage";
import { LessonsPage } from "./pages/LessonsPage";
import { CommunicationPage } from "./pages/CommunicationPage";
import { ReadingsPage } from "./pages/ReadingsPage";
import { PracticeLabPage } from "./pages/PracticeLabPage";
import { DevanagariPage } from "./pages/DevanagariPage";
import { FlashcardsPage } from "./pages/FlashcardsPage";
import { TimerPage } from "./pages/TimerPage";
import { SpeakingPage } from "./pages/SpeakingPage";

export const App: React.FC = () => {
  return (
    <ProgressProvider>
      <BrowserRouter>
        <Routes>
          <Route element={<AppShell />}>
            <Route path="/" element={<HomePage />} />
            <Route path="/dashboard" element={<DashboardPage />} />
            <Route path="/lessons" element={<LessonsPage />} />
            <Route path="/lessons/:id" element={<LessonsPage />} />
            <Route path="/communication" element={<CommunicationPage />} />
            <Route path="/communication/:id" element={<CommunicationPage />} />
            <Route path="/readings" element={<ReadingsPage />} />
            <Route path="/readings/:id" element={<ReadingsPage />} />
            <Route path="/practice" element={<PracticeLabPage />} />
            <Route path="/devanagari" element={<DevanagariPage />} />
            <Route path="/flashcards" element={<FlashcardsPage />} />
            <Route path="/timer" element={<TimerPage />} />
            <Route path="/speaking" element={<SpeakingPage />} />
            <Route path="*" element={<Navigate to="/" replace />} />
          </Route>
        </Routes>
      </BrowserRouter>
    </ProgressProvider>
  );
};

export default App;

