import React, { useState } from "react";
import { NavLink, Outlet } from "react-router-dom";
import {
  BookOpen,
  BookText,
  Clock,
  Compass,
  Eye,
  EyeOff,
  Grid2X2,
  Layers,
  Menu,
  MessageSquare,
  Mic,
  PenTool,
  X,
} from "lucide-react";
import { useProgress } from "../context/ProgressContext";

const NAV_ITEMS = [
  { to: "/dashboard", numeral: "I", label: "Lộ trình", icon: Grid2X2 },
  { to: "/lessons", numeral: "II", label: "Bài học", icon: BookOpen },
  { to: "/readings", numeral: "III", label: "Đọc hiểu", icon: BookText },
  { to: "/communication", numeral: "IV", label: "Giao tiếp", icon: MessageSquare },
  { to: "/practice", numeral: "V", label: "Luyện tập", icon: Compass },
  { to: "/devanagari", numeral: "VI", label: "Chữ viết", icon: PenTool },
  { to: "/flashcards", numeral: "VII", label: "SM-2", icon: Layers },
  { to: "/timer", numeral: "VIII", label: "60 Phút", icon: Clock },
  { to: "/speaking", numeral: "IX", label: "Thu âm", icon: Mic },
];

export const AppShell: React.FC = () => {
  const { progress, setHideRomanization, isPastDay21, currentDayNumber } = useProgress();
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);

  return (
    <div className="min-h-screen flex flex-col bg-white text-[#111111]">
      {/* Classic Academic Masthead */}
      <header className="sticky top-0 z-40 bg-white border-b-2 border-[#111111]">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="h-16 flex items-center justify-between gap-4">
            {/* Brand Title */}
            <NavLink to="/dashboard" className="flex items-baseline gap-3 group min-h-[44px] items-center">
              <span className="font-serif-academic text-xl sm:text-2xl font-bold tracking-tight text-[#111111]">
                NAMASTE 90
              </span>
              <span className="font-devanagari text-lg text-[#52525b] hidden sm:inline">
                नमस्ते ९०
              </span>
              <span className="hidden md:inline-block text-[11px] font-mono-academic uppercase tracking-widest border border-[#111111] px-1.5 py-0.5 text-[#111111]">
                Ngày {String(currentDayNumber).padStart(2, "0")}/180
              </span>
            </NavLink>

            {/* Desktop Navigation */}
            <nav className="hidden xl:flex items-center gap-0.5" aria-label="Điều hướng chính">
              {NAV_ITEMS.map((item) => (
                <NavLink
                  key={item.to}
                  to={item.to}
                  className={({ isActive }) =>
                    `px-2.5 py-2 text-[12px] font-medium tracking-tight border transition-colors duration-150 flex items-center gap-1 min-h-[38px] whitespace-nowrap ${isActive
                      ? "bg-[#111111] text-white border-[#111111]"
                      : "bg-white text-[#111111] border-transparent hover:border-[#111111]"
                    }`
                  }
                >
                  <span className="font-mono-academic text-[10px] opacity-70">{item.numeral}.</span>
                  <span>{item.label}</span>
                </NavLink>
              ))}
            </nav>

            {/* Right Controls */}
            <div className="flex items-center gap-2">
              <button
                type="button"
                onClick={() => setHideRomanization(!progress.hideRomanization)}
                title="Bật hoặc ẩn phiên âm Latinh toàn ứng dụng (khuyến nghị ẩn sau Ngày 21)"
                className={`min-h-[40px] px-3 py-1.5 text-xs font-mono-academic uppercase tracking-wider border flex items-center gap-2 transition-colors duration-150 cursor-pointer ${progress.hideRomanization
                    ? "bg-[#111111] text-white border-[#111111]"
                    : "bg-white text-[#111111] border-[#111111] hover:bg-[#f4f4f5]"
                  }`}
              >
                {progress.hideRomanization ? (
                  <>
                    <EyeOff className="w-3.5 h-3.5 stroke-[1.75]" />
                    <span className="hidden sm:inline">Ẩn Latinh</span>
                  </>
                ) : (
                  <>
                    <Eye className="w-3.5 h-3.5 stroke-[1.75]" />
                    <span className="hidden sm:inline">Hiện Latinh</span>
                  </>
                )}
              </button>

              <button
                type="button"
                onClick={() => setMobileMenuOpen((v) => !v)}
                aria-label="Mở trình đơn"
                className="xl:hidden min-w-[44px] min-h-[44px] flex items-center justify-center border border-[#111111] bg-white text-[#111111]"
              >
                {mobileMenuOpen ? <X className="w-5 h-5" /> : <Menu className="w-5 h-5" />}
              </button>
            </div>
          </div>
        </div>

        {/* Day 21+ Discipline Banner */}
        {isPastDay21 && !progress.hideRomanization && (
          <div className="bg-[#111111] text-white border-t border-[#3f3f46]">
            <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-2 flex flex-wrap items-center justify-between gap-2 text-xs">
              <span className="font-mono-academic tracking-wide">
                KỶ LUẬT NGÀY 21+ (QUY TẮC RUPERT SNELL): Bạn đã vượt mốc Ngày 21 — nên ẩn phiên âm Latinh để đọc trực tiếp chữ Devanagari.
              </span>
              <button
                type="button"
                onClick={() => setHideRomanization(true)}
                className="px-2.5 py-1 bg-white text-[#111111] font-mono-academic uppercase tracking-wider text-[11px] font-semibold cursor-pointer hover:bg-[#e4e4e7]"
              >
                Kích hoạt ngay
              </button>
            </div>
          </div>
        )}

        {/* Mobile Drawer */}
        {mobileMenuOpen && (
          <div className="xl:hidden border-t border-[#111111] bg-white">
            <nav className="max-w-7xl mx-auto px-4 py-3 grid grid-cols-1 sm:grid-cols-2 gap-1.5">
              {NAV_ITEMS.map((item) => {
                const Icon = item.icon;
                return (
                  <NavLink
                    key={item.to}
                    to={item.to}
                    onClick={() => setMobileMenuOpen(false)}
                    className={({ isActive }) =>
                      `px-3 py-3 text-sm font-medium border flex items-center gap-2.5 min-h-[44px] ${isActive
                        ? "bg-[#111111] text-white border-[#111111]"
                        : "bg-white text-[#111111] border-[#d4d4d8]"
                      }`
                    }
                  >
                    <Icon className="w-4 h-4 stroke-[1.5]" />
                    <span className="font-mono-academic text-xs opacity-70">{item.numeral}.</span>
                    <span>{item.label}</span>
                  </NavLink>
                );
              })}
            </nav>
          </div>
        )}
      </header>

      {/* Main Content Area */}
      <main className="flex-1 w-full max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <Outlet />
      </main>

      {/* Classical Academic Footer */}
      <footer className="border-t-2 border-[#111111] bg-[#fafafa] mt-12">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6 flex flex-col md:flex-row justify-between gap-4 text-xs text-[#52525b]">
          <div>
            <p className="font-serif-academic text-sm font-semibold text-[#111111]">
              Namaste 90 — Giáo trình tiếng Hindi học thuật 180 ngày cho người Việt (A0 → B1 · Tập I &amp; Tập II)
            </p>
            <p className="mt-1">
              Hệ thống học liệu tổng hợp từ các giáo trình chuẩn học thuật: UT Austin (First Year Hindi Course), FSI (Hindi Active Introduction), Michigan State University (Basic Hindi), Rupert Snell (SOAS) và Usha R. Jain (UC Berkeley).
            </p>
          </div>
          <div className="font-mono-academic text-[11px] uppercase tracking-wider md:text-right space-y-1">
            <p>Audio: Microsoft Neural hi-IN (Swara &amp; Madhur · Miễn phí)</p>
            <p>Video: Remotion 4 · Phụ đề WebVTT 3 lớp · Netlify Ready</p>
          </div>
        </div>
      </footer>
    </div>
  );
};

