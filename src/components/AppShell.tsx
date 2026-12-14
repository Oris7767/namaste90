import React, { useEffect, useRef, useState } from "react";
import { Link, NavLink, Outlet, useLocation } from "react-router-dom";
import {
  ArrowUp,
  BookOpen,
  BookText,
  ChevronDown,
  Clock,
  Compass,
  Eye,
  EyeOff,
  Grid2X2,
  Home,
  Layers,
  Menu,
  MessageSquare,
  Mic,
  PenTool,
  X,
} from "lucide-react";
import { useProgress } from "../context/ProgressContext";

interface NavSubItem {
  to: string;
  label: string;
  desc: string;
  icon: React.ComponentType<{ className?: string }>;
}

const PRIMARY_LINKS = [
  { to: "/", label: "Trang chủ", end: true, icon: Home },
  { to: "/dashboard", label: "Lộ trình", end: false, icon: Grid2X2 },
  { to: "/lessons", label: "Bài học", end: false, icon: BookOpen },
];

const SKILL_ITEMS: NavSubItem[] = [
  {
    to: "/devanagari",
    label: "Chữ viết Devanagari",
    desc: "46 ký tự, vị trí lưỡi & bảng tập viết",
    icon: PenTool,
  },
  {
    to: "/readings",
    label: "Đọc hiểu văn hóa",
    desc: "16 bài đọc phân cấp A0+ → B1",
    icon: BookText,
  },
  {
    to: "/communication",
    label: "Giao tiếp thực tế",
    desc: "8 tình huống · 80 mẫu câu & hội thoại",
    icon: MessageSquare,
  },
];

const PRACTICE_ITEMS: NavSubItem[] = [
  {
    to: "/flashcards",
    label: "Thẻ từ vựng SM-2",
    desc: "927 thẻ lặp lại ngắt quãng kèm giống từ",
    icon: Layers,
  },
  {
    to: "/practice",
    label: "Phòng Luyện tập",
    desc: "Số đếm 0–100, Đồng hồ, 20 FSI & 12 Kỳ thi",
    icon: Compass,
  },
  {
    to: "/speaking",
    label: "Phòng Thu âm",
    desc: "Đối chiếu giọng bản xứ & Chốt sổ tuần",
    icon: Mic,
  },
  {
    to: "/timer",
    label: "Đồng hồ 60 phút",
    desc: "4 khung học kỷ luật (15 · 20 · 15 · 10)",
    icon: Clock,
  },
];

type OpenMenu = "skills" | "practice" | null;

export const AppShell: React.FC = () => {
  const { progress, setHideRomanization, isPastDay21, currentDayNumber } = useProgress();
  const location = useLocation();
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);
  const [openDropdown, setOpenDropdown] = useState<OpenMenu>(null);
  const navRef = useRef<HTMLDivElement>(null);

  const isSkillsActive = SKILL_ITEMS.some((item) => location.pathname.startsWith(item.to));
  const isPracticeActive = PRACTICE_ITEMS.some((item) => location.pathname.startsWith(item.to));

  // Close menus on route change
  useEffect(() => {
    setOpenDropdown(null);
    setMobileMenuOpen(false);
  }, [location.pathname, location.search]);

  // Close dropdown on outside click or Escape
  useEffect(() => {
    const handlePointerDown = (e: MouseEvent) => {
      if (navRef.current && !navRef.current.contains(e.target as Node)) {
        setOpenDropdown(null);
      }
    };
    const handleKeyDown = (e: KeyboardEvent) => {
      if (e.key === "Escape") {
        setOpenDropdown(null);
        setMobileMenuOpen(false);
      }
    };
    document.addEventListener("mousedown", handlePointerDown);
    document.addEventListener("keydown", handleKeyDown);
    return () => {
      document.removeEventListener("mousedown", handlePointerDown);
      document.removeEventListener("keydown", handleKeyDown);
    };
  }, []);

  const scrollToTop = () => {
    window.scrollTo({ top: 0, behavior: "smooth" });
  };

  return (
    <div className="min-h-screen flex flex-col bg-white text-[#111111]">
      {/* Academic Masthead Header */}
      <header className="sticky top-0 z-40 bg-white/95 backdrop-blur-sm border-b-2 border-[#111111]">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="h-16 flex items-center justify-between gap-4">
            {/* Brand Title */}
            <Link
              to="/"
              className="flex items-center gap-2.5 group min-h-[44px] shrink-0 focus-visible:outline-2 focus-visible:outline-[#111111] focus-visible:outline-offset-2"
            >
              <span className="font-serif-academic text-xl sm:text-2xl font-bold tracking-tight text-[#111111]">
                NAMASTE 90
              </span>
              <span className="font-devanagari text-base sm:text-lg text-[#52525b] hidden sm:inline pt-0.5">
                नमस्ते ९०
              </span>
            </Link>

            {/* Desktop Navigation (5 clean top-level slots, visible from lg+) */}
            <div ref={navRef} className="hidden lg:flex items-center gap-1" role="navigation" aria-label="Điều hướng chính">
              {PRIMARY_LINKS.map((item) => (
                <NavLink
                  key={item.to}
                  to={item.to}
                  end={item.end}
                  className={({ isActive }) =>
                    `px-3.5 py-2 text-[13px] font-medium tracking-tight border transition-colors duration-150 inline-flex items-center min-h-[40px] whitespace-nowrap ${
                      isActive
                        ? "bg-[#111111] text-white border-[#111111]"
                        : "bg-white text-[#111111] border-transparent hover:border-[#111111]"
                    }`
                  }
                >
                  {item.label}
                </NavLink>
              ))}

              {/* Skills Dropdown */}
              <div className="relative">
                <button
                  type="button"
                  aria-expanded={openDropdown === "skills"}
                  aria-haspopup="menu"
                  onClick={() => setOpenDropdown((cur) => (cur === "skills" ? null : "skills"))}
                  className={`px-3.5 py-2 text-[13px] font-medium tracking-tight border transition-colors duration-150 inline-flex items-center gap-1.5 min-h-[40px] whitespace-nowrap cursor-pointer ${
                    isSkillsActive || openDropdown === "skills"
                      ? "bg-[#111111] text-white border-[#111111]"
                      : "bg-white text-[#111111] border-transparent hover:border-[#111111]"
                  }`}
                >
                  <span>Kỹ năng</span>
                  <ChevronDown
                    className={`w-3.5 h-3.5 transition-transform duration-150 ${
                      openDropdown === "skills" ? "rotate-180" : ""
                    }`}
                  />
                </button>

                {openDropdown === "skills" && (
                  <div
                    role="menu"
                    className="absolute left-0 top-full mt-2 w-72 bg-white border-2 border-[#111111] shadow-[0_14px_30px_-10px_rgba(17,17,17,0.16)] divide-y divide-[#e4e4e7] z-50"
                  >
                    {SKILL_ITEMS.map((item) => {
                      const Icon = item.icon;
                      return (
                        <NavLink
                          key={item.to}
                          to={item.to}
                          role="menuitem"
                          className={({ isActive }) =>
                            `px-4 py-3 flex items-start gap-3 transition-colors duration-150 ${
                              isActive
                                ? "bg-[#111111] text-white"
                                : "bg-white text-[#111111] hover:bg-[#fafafa]"
                            }`
                          }
                        >
                          {({ isActive }) => (
                            <>
                              <Icon className="w-4 h-4 shrink-0 mt-0.5 stroke-[1.75]" />
                              <div className="min-w-0">
                                <p className="text-[13px] font-semibold leading-snug">{item.label}</p>
                                <p
                                  className={`text-[11px] mt-0.5 leading-snug ${
                                    isActive ? "text-[#d4d4d8]" : "text-[#52525b]"
                                  }`}
                                >
                                  {item.desc}
                                </p>
                              </div>
                            </>
                          )}
                        </NavLink>
                      );
                    })}
                  </div>
                )}
              </div>

              {/* Practice Dropdown */}
              <div className="relative">
                <button
                  type="button"
                  aria-expanded={openDropdown === "practice"}
                  aria-haspopup="menu"
                  onClick={() => setOpenDropdown((cur) => (cur === "practice" ? null : "practice"))}
                  className={`px-3.5 py-2 text-[13px] font-medium tracking-tight border transition-colors duration-150 inline-flex items-center gap-1.5 min-h-[40px] whitespace-nowrap cursor-pointer ${
                    isPracticeActive || openDropdown === "practice"
                      ? "bg-[#111111] text-white border-[#111111]"
                      : "bg-white text-[#111111] border-transparent hover:border-[#111111]"
                  }`}
                >
                  <span>Thực hành</span>
                  <ChevronDown
                    className={`w-3.5 h-3.5 transition-transform duration-150 ${
                      openDropdown === "practice" ? "rotate-180" : ""
                    }`}
                  />
                </button>

                {openDropdown === "practice" && (
                  <div
                    role="menu"
                    className="absolute right-0 top-full mt-2 w-76 bg-white border-2 border-[#111111] shadow-[0_14px_30px_-10px_rgba(17,17,17,0.16)] divide-y divide-[#e4e4e7] z-50"
                  >
                    {PRACTICE_ITEMS.map((item) => {
                      const Icon = item.icon;
                      return (
                        <NavLink
                          key={item.to}
                          to={item.to}
                          role="menuitem"
                          className={({ isActive }) =>
                            `px-4 py-3 flex items-start gap-3 transition-colors duration-150 ${
                              isActive
                                ? "bg-[#111111] text-white"
                                : "bg-white text-[#111111] hover:bg-[#fafafa]"
                            }`
                          }
                        >
                          {({ isActive }) => (
                            <>
                              <Icon className="w-4 h-4 shrink-0 mt-0.5 stroke-[1.75]" />
                              <div className="min-w-0">
                                <p className="text-[13px] font-semibold leading-snug">{item.label}</p>
                                <p
                                  className={`text-[11px] mt-0.5 leading-snug ${
                                    isActive ? "text-[#d4d4d8]" : "text-[#52525b]"
                                  }`}
                                >
                                  {item.desc}
                                </p>
                              </div>
                            </>
                          )}
                        </NavLink>
                      );
                    })}
                  </div>
                )}
              </div>
            </div>

            {/* Right Controls */}
            <div className="flex items-center gap-2 shrink-0">
              <Link
                to="/dashboard"
                title="Xem tiến độ 180 ngày cá nhân"
                className="hidden sm:inline-flex items-center min-h-[40px] px-2.5 py-1.5 text-[11px] font-mono-academic uppercase tracking-wider border border-[#d4d4d8] bg-[#fafafa] text-[#111111] hover:border-[#111111] transition-colors duration-150 tabular-nums"
              >
                Ngày {String(currentDayNumber).padStart(2, "0")}/180
              </Link>

              <button
                type="button"
                onClick={() => setHideRomanization(!progress.hideRomanization)}
                title="Bật hoặc ẩn phiên âm Latinh toàn ứng dụng (khuyến nghị ẩn từ Ngày 21)"
                className={`min-h-[40px] px-3 py-1.5 text-xs font-mono-academic uppercase tracking-wider border flex items-center gap-1.5 transition-colors duration-150 cursor-pointer ${
                  progress.hideRomanization
                    ? "bg-[#111111] text-white border-[#111111]"
                    : "bg-white text-[#111111] border-[#111111] hover:bg-[#f4f4f5]"
                }`}
              >
                {progress.hideRomanization ? (
                  <>
                    <EyeOff className="w-3.5 h-3.5 stroke-[1.75]" />
                    <span className="hidden md:inline">Ẩn Latinh</span>
                  </>
                ) : (
                  <>
                    <Eye className="w-3.5 h-3.5 stroke-[1.75]" />
                    <span className="hidden md:inline">Hiện Latinh</span>
                  </>
                )}
              </button>

              <button
                type="button"
                onClick={() => setMobileMenuOpen((v) => !v)}
                aria-label={mobileMenuOpen ? "Đóng trình đơn" : "Mở trình đơn"}
                aria-expanded={mobileMenuOpen}
                className="lg:hidden min-w-[44px] min-h-[44px] flex items-center justify-center border border-[#111111] bg-white text-[#111111] cursor-pointer"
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

        {/* Mobile / Tablet Drawer (Cleanly Grouped) */}
        {mobileMenuOpen && (
          <div className="lg:hidden border-t border-[#111111] bg-white max-h-[calc(100vh-4rem)] overflow-y-auto">
            <nav className="max-w-7xl mx-auto px-4 py-4 space-y-5" aria-label="Điều hướng di động">
              <div className="space-y-1.5">
                <p className="font-mono-academic text-[10px] uppercase tracking-widest text-[#71717a] px-1">
                  Tổng quan &amp; Giáo trình
                </p>
                <div className="grid grid-cols-1 sm:grid-cols-3 gap-1.5">
                  {PRIMARY_LINKS.map((item) => {
                    const Icon = item.icon;
                    return (
                      <NavLink
                        key={item.to}
                        to={item.to}
                        end={item.end}
                        className={({ isActive }) =>
                          `px-3.5 py-3 text-sm font-medium border flex items-center gap-2.5 min-h-[44px] ${
                            isActive
                              ? "bg-[#111111] text-white border-[#111111]"
                              : "bg-white text-[#111111] border-[#d4d4d8]"
                          }`
                        }
                      >
                        <Icon className="w-4 h-4 stroke-[1.6]" />
                        <span>{item.label}</span>
                      </NavLink>
                    );
                  })}
                </div>
              </div>

              <div className="space-y-1.5">
                <p className="font-mono-academic text-[10px] uppercase tracking-widest text-[#71717a] px-1">
                  Kỹ năng ngôn ngữ
                </p>
                <div className="grid grid-cols-1 sm:grid-cols-3 gap-1.5">
                  {SKILL_ITEMS.map((item) => {
                    const Icon = item.icon;
                    return (
                      <NavLink
                        key={item.to}
                        to={item.to}
                        className={({ isActive }) =>
                          `px-3.5 py-3 text-sm font-medium border flex items-center gap-2.5 min-h-[44px] ${
                            isActive
                              ? "bg-[#111111] text-white border-[#111111]"
                              : "bg-white text-[#111111] border-[#d4d4d8]"
                          }`
                        }
                      >
                        <Icon className="w-4 h-4 stroke-[1.6]" />
                        <span>{item.label}</span>
                      </NavLink>
                    );
                  })}
                </div>
              </div>

              <div className="space-y-1.5">
                <p className="font-mono-academic text-[10px] uppercase tracking-widest text-[#71717a] px-1">
                  Công cụ thực hành
                </p>
                <div className="grid grid-cols-1 sm:grid-cols-2 gap-1.5">
                  {PRACTICE_ITEMS.map((item) => {
                    const Icon = item.icon;
                    return (
                      <NavLink
                        key={item.to}
                        to={item.to}
                        className={({ isActive }) =>
                          `px-3.5 py-3 text-sm font-medium border flex items-center gap-2.5 min-h-[44px] ${
                            isActive
                              ? "bg-[#111111] text-white border-[#111111]"
                              : "bg-white text-[#111111] border-[#d4d4d8]"
                          }`
                        }
                      >
                        <Icon className="w-4 h-4 stroke-[1.6]" />
                        <span>{item.label}</span>
                      </NavLink>
                    );
                  })}
                </div>
              </div>
            </nav>
          </div>
        )}
      </header>

      {/* Main Content Area */}
      <main className="flex-1 w-full max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 sm:py-10">
        <Outlet />
      </main>

      {/* Academic Directory Footer */}
      <footer className="border-t-2 border-[#111111] bg-[#fafafa] mt-14">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-10 space-y-8">
          <div className="grid grid-cols-1 md:grid-cols-12 gap-8">
            {/* Brand & Academic Basis */}
            <div className="md:col-span-5 space-y-3">
              <Link to="/" className="inline-flex items-baseline gap-2.5">
                <span className="font-serif-academic text-xl font-bold tracking-tight text-[#111111]">
                  NAMASTE 90
                </span>
                <span className="font-devanagari text-base text-[#52525b]">नमस्ते ९०</span>
              </Link>
              <p className="text-xs sm:text-sm text-[#3f3f46] leading-relaxed">
                Chương trình tự học tiếng Hindi học thuật 180 ngày (Tập I: A0→A2 · Tập II: A2→B1)
                thiết kế chuyên biệt cho người Việt với đối chiếu ngữ âm, ngữ pháp SOV và văn hóa Ấn Độ.
              </p>
              <p className="text-xs text-[#52525b] leading-relaxed">
                Biên soạn dựa trên hệ thống giáo trình đại học chuẩn mực: UT Austin (First Year
                Hindi Course), FSI (Hindi Active Introduction), Michigan State University (Basic
                Hindi), Rupert Snell (SOAS) và Usha R. Jain (UC Berkeley).
              </p>
            </div>

            {/* Curriculum Links */}
            <div className="md:col-span-3 space-y-3">
              <h2 className="font-mono-academic text-[11px] uppercase tracking-widest font-semibold text-[#111111]">
                Chương trình học
              </h2>
              <ul className="space-y-2 text-xs sm:text-[13px] text-[#3f3f46]">
                <li>
                  <Link to="/" className="hover:text-[#111111] hover:underline underline-offset-4">
                    Trang chủ &amp; Phương pháp học
                  </Link>
                </li>
                <li>
                  <Link to="/dashboard" className="hover:text-[#111111] hover:underline underline-offset-4">
                    Lộ trình cá nhân 180 ngày
                  </Link>
                </li>
                <li>
                  <Link to="/lessons" className="hover:text-[#111111] hover:underline underline-offset-4">
                    48 Bài học chuyên sâu (Tập I &amp; II)
                  </Link>
                </li>
                <li>
                  <Link to="/devanagari" className="hover:text-[#111111] hover:underline underline-offset-4">
                    Chữ viết Devanagari &amp; Tập viết
                  </Link>
                </li>
                <li>
                  <Link to="/readings" className="hover:text-[#111111] hover:underline underline-offset-4">
                    16 Bài đọc hiểu văn hóa (A0+ → B1)
                  </Link>
                </li>
              </ul>
            </div>

            {/* Skills & Practice Links */}
            <div className="md:col-span-4 space-y-3">
              <h2 className="font-mono-academic text-[11px] uppercase tracking-widest font-semibold text-[#111111]">
                Kỹ năng &amp; Thực hành
              </h2>
              <ul className="space-y-2 text-xs sm:text-[13px] text-[#3f3f46]">
                <li>
                  <Link to="/communication" className="hover:text-[#111111] hover:underline underline-offset-4">
                    8 Tình huống giao tiếp thực tế (80 mẫu câu)
                  </Link>
                </li>
                <li>
                  <Link to="/practice" className="hover:text-[#111111] hover:underline underline-offset-4">
                    Số đếm 0–100, Đồng hồ Ấn &amp; 20 bài FSI
                  </Link>
                </li>
                <li>
                  <Link
                    to="/practice?tab=checkpoints"
                    className="hover:text-[#111111] hover:underline underline-offset-4"
                  >
                    12 Kỳ thi đánh giá Chặng (mốc 15 ngày)
                  </Link>
                </li>
                <li>
                  <Link to="/flashcards" className="hover:text-[#111111] hover:underline underline-offset-4">
                    927 Thẻ từ vựng SM-2 &amp; Từ điển đối chiếu
                  </Link>
                </li>
                <li>
                  <Link to="/timer" className="hover:text-[#111111] hover:underline underline-offset-4">
                    Đồng hồ học 60 phút
                  </Link>
                  <span className="mx-1.5 text-[#a1a1aa]">·</span>
                  <Link to="/speaking" className="hover:text-[#111111] hover:underline underline-offset-4">
                    Phòng Thu âm đối chiếu
                  </Link>
                </li>
              </ul>
            </div>
          </div>

          {/* Bottom Colophon */}
          <div className="border-t border-[#d4d4d8] pt-5 flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 text-[11px] font-mono-academic text-[#52525b]">
            <p>
              NAMASTE 90 · CHƯƠNG TRÌNH TIẾNG HINDI HỌC THUẬT CHO NGƯỜI VIỆT (A0 → B1)
            </p>
            <div className="flex items-center gap-4">
              <span className="hidden md:inline">NHỊP HỌC: 60 PHÚT/NGÀY · CẮT PHIÊN ÂM NGÀY 21</span>
              <button
                type="button"
                onClick={scrollToTop}
                className="inline-flex items-center gap-1 text-[#111111] hover:underline underline-offset-4 uppercase tracking-wider cursor-pointer"
              >
                <span>Lên đầu trang</span>
                <ArrowUp className="w-3.5 h-3.5" />
              </button>
            </div>
          </div>
        </div>
      </footer>
    </div>
  );
};
