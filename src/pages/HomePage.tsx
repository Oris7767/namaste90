import React, { useMemo, useState } from "react";
import { Link } from "react-router-dom";
import {
  ArrowDown,
  ArrowRight,
  BookOpen,
  BookText,
  Clock,
  Compass,
  Globe2,
  Grid2X2,
  History,
  Layers,
  MessageSquare,
  PenTool,
} from "lucide-react";
import {
  CHECKPOINTS,
  COMMUNICATION_SCENARIOS,
  FSI_DRILLS,
  LESSONS,
  PHASES,
  READINGS,
  VOCAB_CARDS,
} from "../lib/data";
import { useProgress } from "../context/ProgressContext";

const DAILY_RHYTHM = [
  {
    numeral: "I",
    minutes: 15,
    widthClass: "md:w-[25%]",
    title: "Chữ viết & Luyện tai",
    summary:
      "Tập viết tay 5–8 ký tự mới (Tập I) hoặc đọc thành tiếng 1 đoạn bài đọc văn hóa (Tập II) và phân biệt cặp âm tối thiểu.",
    why: "Kích hoạt trí nhớ vận động tay và độ nhạy với âm bật hơi / uốn lưỡi ngay đầu buổi.",
    to: "/devanagari",
    cta: "Mở Chữ viết",
  },
  {
    numeral: "II",
    minutes: 20,
    widthClass: "md:w-[33%]",
    title: "Bài giảng & Ngữ pháp",
    summary:
      "Xem video khẩu hình, nắm vững 1 công thức cốt lõi, đọc phần đối chiếu Việt–Hindi và làm trọn bộ 8 bài tập biến cách.",
    why: "Hiểu bản chất cấu trúc câu SOV thay vì học thuộc máy móc từng câu rời rạc.",
    to: "/lessons",
    cta: "Vào Bài học",
  },
  {
    numeral: "III",
    minutes: 15,
    widthClass: "md:w-[25%]",
    title: "Shadowing & Phản xạ FSI",
    summary:
      "Nghe chậm 0.75x → nhại lại trong khoảng nghỉ → nghe chuẩn 1.0x, kết hợp khoan mẫu câu ngược từ cuối câu (Backwards Buildup).",
    why: "Chuyển kiến thức ngữ pháp từ vùng suy nghĩ chậm sang phản xạ miệng tự nhiên.",
    to: "/practice?tab=fsi",
    cta: "Luyện FSI",
  },
  {
    numeral: "IV",
    minutes: 10,
    widthClass: "md:w-[17%]",
    title: "Chốt thẻ SM-2",
    summary:
      "Xử lý toàn bộ thẻ đến hạn trong ngày. Đọc to từng từ kèm giống [m.]/[f.] và tự chấm 4 mức độ nhớ.",
    why: "Thuật toán lặp lại ngắt quãng giữ vững 927 từ cốt lõi với thời gian ôn tối thiểu.",
    to: "/flashcards",
    cta: "Ôn SM-2",
  },
];

const HINDI_IMPORTANCE = [
  {
    stat: "600M+",
    label: "Top 3 ngôn ngữ phổ biến nhất thế giới",
    detail:
      "Hơn 600 triệu người sử dụng tiếng Hindi như tiếng mẹ đẻ và ngôn ngữ thứ hai, giữ vai trò ngôn ngữ giao tiếp chung rộng khắp Bắc Ấn Độ và cộng đồng Nam Á toàn cầu.",
  },
  {
    stat: "Kinh tế & Hợp tác",
    label: "Cánh cửa vào nền kinh tế đông dân nhất hành tinh",
    detail:
      "Ấn Độ là đối tác chiến lược toàn diện của Việt Nam và trung tâm công nghệ thông tin, dược phẩm, sản xuất toàn cầu. Biết tiếng Hindi tạo lợi thế khác biệt trong thương mại, ngoại giao và nghiên cứu.",
  },
  {
    stat: "Văn hóa & Tri thức",
    label: "Tiếp cận trực tiếp văn hóa, điện ảnh & triết học",
    detail:
      "Mở khóa nguyên bản văn học Ấn Độ, điện ảnh Bollywood, âm nhạc, Yoga, triết học phương Đông và hành trình khám phá các vùng đất di sản từ Delhi, Agra, Jaipur đến Varanasi.",
  },
  {
    stat: "Hindi – Urdu",
    label: "Học một ngôn ngữ, giao tiếp cả vùng Nam Á",
    detail:
      "Ở tầng khẩu ngữ hằng ngày, tiếng Hindi và tiếng Urdu chia sẻ cùng khung ngữ pháp và vốn từ cốt lõi (Hindustani), giúp bạn dễ dàng hiểu và trò chuyện với hàng trăm triệu người ở khắp Nam Á.",
  },
];

const HINDI_HISTORY = [
  {
    era: "~1500 – 500 TCN",
    stage: "Cổ Ấn–Aryan",
    name: "Tiếng Phạn (संस्कृत · Sanskrit)",
    desc: "Khởi nguồn từ tiếng Phạn Vệ-đà và Phạn cổ điển được nhà ngữ pháp học Pāṇini chuẩn hóa. Đây là cội nguồn của hệ thống âm vị khoa học và lớp từ vựng học thuật (तत्सम) trong tiếng Hindi.",
  },
  {
    era: "~500 TCN – 1000 CN",
    stage: "Trung Ấn–Aryan",
    name: "Prakrit & Apabhramsha",
    desc: "Từ ngôn ngữ kinh điển, tiếng nói đại chúng phát triển qua các phương ngữ Prakrit (đặc biệt là Shauraseni ở Bắc Ấn) rồi Apabhramsha — dần tinh giản biến cách và hình thành cấu trúc trợ từ hiện đại.",
  },
  {
    era: "Thế kỷ XI – XVIII",
    stage: "Tiền hiện đại",
    name: "Thơ ca Bhakti & Giao thoa Hindustani",
    desc: "Các phương ngữ vùng sông Hằng như Braj Bhasha, Awadhi và Khari Boli nở rộ qua tác phẩm của Kabir, Tulsidas, Surdas; đồng thời giao thoa sâu sắc với tiếng Ba Tư – Ả Rập tạo nên ngôn ngữ chung Hindustani.",
  },
  {
    era: "Thế kỷ XIX – Nay",
    stage: "Hiện đại",
    name: "Tiếng Hindi Chuẩn (मानक हिन्दी)",
    desc: "Văn xuôi hiện đại phát triển trên nền phương ngữ Khari Boli (vùng Delhi) viết bằng chữ Devanagari. Ngày 14/09/1949, Hiến pháp Ấn Độ chính thức công nhận tiếng Hindi là ngôn ngữ chính thức của Liên bang.",
  },
];

const STUDY_PRINCIPLES = [
  {
    num: "01",
    tag: "KỶ LUẬT CHỮ VIẾT",
    title: "Cắt hoàn toàn phiên âm Latinh từ Ngày 21",
    body: "Trong 20 ngày đầu, phiên âm Latinh giúp bạn kiểm tra trường độ nguyên âm và quy tắc lược âm Schwa. Từ Ngày 21 trở đi, hãy bật nút «Ẩn Latinh» ngay trên thanh đầu trang để não bộ đọc trực tiếp mặt chữ Devanagari — đây là bước ngoặt giúp bạn đọc hiểu văn bản thật và hết phụ thuộc vào chữ quốc ngữ.",
  },
  {
    num: "02",
    tag: "NGỮ PHÁP CỐT LÕI",
    title: "Học danh từ luôn kèm Giống [m.]/[f.], học động từ nhớ nhãn [N]",
    body: "Mọi danh từ tiếng Hindi đều có giống đực [m.] hoặc giống cái [f.] — yếu tố quyết định đuôi tính từ, giới từ sở hữu (का/की/के) và động từ trong cả câu. Song song đó, nhớ nhãn [N] trên thẻ từ vựng giúp bạn dùng đúng tiểu từ Tác cách ने ở thì quá khứ hoàn thành.",
  },
  {
    num: "03",
    tag: "TƯ DUY CÚ PHÁP",
    title: "Phá thói quen SVO bằng kỹ thuật đọc ngược cuối câu",
    body: "Tiếng Việt đặt động từ ở giữa (Tôi uống trà), còn tiếng Hindi luôn đẩy động từ xuống cuối câu (मैं चाय पीता हूँ). Khi luyện trong mục FSI, hãy tập theo bước Backwards Buildup — ghép từ cụm động từ cuối câu ngược dần lên chủ ngữ để miệng quen nhịp SOV tự động.",
  },
  {
    num: "04",
    tag: "CHUẨN NGỮ ÂM",
    title: "Phân tách 4 cặp âm dễ nhầm của người Việt ngay từ Chặng I",
    body: "Tiếng Hindi phân biệt nghĩa bằng độ bật hơi (पल vs. फल), vị trí đầu lưỡi răng–uốn lưỡi (दाल vs. डाल), trường độ nguyên âm ngắn–dài (कम vs. काम) và âm mũi hóa. Hãy dành 5 phút mỗi ngày nghe cặp âm tối thiểu và quan sát sơ đồ khẩu hình để chỉnh đúng vị trí lưỡi ngay từ đầu.",
  },
  {
    num: "05",
    tag: "ĐO LƯỜNG TIẾN BỘ",
    title: "Chốt sổ thu âm Chủ Nhật & Kỳ thi Chặng mỗi 15 ngày",
    body: "Mỗi Chủ Nhật, vào Phòng Thu âm ghi lại 1–2 phút và phát đối chiếu A/B với giọng bản xứ để nghe ra lỗi ngữ điệu mà lúc đang nói bạn không tự nhận thấy. Kết thúc mỗi chặng 15 ngày, hoàn thành Kỳ thi Chặng với chuẩn đạt từ 75% trở lên trước khi bước sang chặng tiếp theo.",
  },
];

export const HomePage: React.FC = () => {
  const { progress, currentDayNumber } = useProgress();
  const [activeTrack, setActiveTrack] = useState<1 | 2>(1);

  const hasProgress =
    progress.completedDays.length > 0 || progress.completedLessons.length > 0;

  const nextLesson = useMemo(
    () => LESSONS.find((l) => !progress.completedLessons.includes(l.id)) ?? LESSONS[0],
    [progress.completedLessons]
  );

  const totalExamples = useMemo(
    () => LESSONS.reduce((sum, l) => sum + l.examples.length, 0),
    []
  );
  const totalExercises = useMemo(
    () => LESSONS.reduce((sum, l) => sum + l.exercises.length, 0),
    []
  );

  const trackPhases = useMemo(
    () => PHASES.filter((p) => p.track === activeTrack),
    [activeTrack]
  );

  const firstLessonOfPhase = (phaseId: number) =>
    LESSONS.find((l) => l.phase === phaseId)?.id ?? "l1";

  const modules = [
    {
      numeral: "I",
      title: "Chữ viết Devanagari & Ngữ âm",
      meta: "46 ký tự · Nukta · 10 cặp âm tối thiểu",
      desc: "Ma trận cấu âm chuẩn Pāṇini kèm sơ đồ lưỡi–môi, bảng tập viết tay có nét mờ hướng dẫn nét bút và bài luyện tai phân biệt bật hơi – uốn lưỡi.",
      to: "/devanagari",
      icon: PenTool,
    },
    {
      numeral: "II",
      title: `${LESSONS.length} Bài giảng Chuyên sâu`,
      meta: `${totalExamples} mẫu câu · ${totalExercises} bài tập`,
      desc: "Mỗi bài gồm 4 học phần liền mạch: Video bài giảng khẩu hình, Lý thuyết đối chiếu Việt–Hindi, Shadowing 2 tốc độ và 8 bài tập biến cách tự chấm.",
      to: "/lessons",
      icon: BookOpen,
    },
    {
      numeral: "III",
      title: `${READINGS.length} Bài đọc Văn hóa Phân cấp`,
      meta: "Trình độ A0+ → B1 · Audio từng đoạn",
      desc: "Từ sinh hoạt hằng ngày, chợ phố, lễ hội Diwali, truyền thuyết Shakuntala đến Agra, Jaipur, Lucknow và bản tin thời sự, kèm chú giải từ vựng và quiz đọc hiểu.",
      to: "/readings",
      icon: BookText,
    },
    {
      numeral: "IV",
      title: `${COMMUNICATION_SCENARIOS.length} Tình huống Giao tiếp Thực tế`,
      meta: "80 mẫu câu · Hội thoại 2 giọng nam–nữ",
      desc: "Ứng dụng ngay trong đời sống và du lịch Ấn Độ: chào hỏi, sân bay, đi chợ mặc cả, nhà hàng, giao thông, khách sạn, trường học và y tế.",
      to: "/communication",
      icon: MessageSquare,
    },
    {
      numeral: "V",
      title: "Phòng Luyện tập & Kỳ thi Chặng",
      meta: `Số 0–100 · Đồng hồ · ${FSI_DRILLS.length} FSI · ${CHECKPOINTS.length} kỳ thi`,
      desc: "Chinh phục bảng số bất quy tắc 0–100, cách xem giờ Ấn Độ (सवा/साढ़े/पौने), 20 bài khoan phản xạ FSI và 12 kỳ thi đánh giá chuẩn đầu ra từng chặng.",
      to: "/practice",
      icon: Compass,
    },
    {
      numeral: "VI",
      title: "Thẻ SM-2 & Phòng Thu âm A/B",
      meta: `${VOCAB_CARDS.length} thẻ từ vựng · Thu âm sóng âm`,
      desc: "Hệ thống thẻ lặp lại ngắt quãng tích hợp từ điển tra cứu giống từ, kết hợp phòng thu âm đối chiếu trực tiếp giọng của bạn với phát âm bản xứ.",
      to: "/flashcards",
      icon: Layers,
    },
  ];

  return (
    <div className="space-y-14 sm:space-y-16">
      {/* HERO: Editorial Program Prospectus */}
      <section className="border-b-2 border-[#111111] pb-10 space-y-8">
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-8 lg:gap-10 items-end">
          <div className="lg:col-span-8 space-y-4">
            <div className="flex flex-wrap items-center gap-x-3 gap-y-1">
              <span className="font-mono-academic text-xs uppercase tracking-[0.16em] text-[#52525b]">
                CHƯƠNG TRÌNH TIẾNG HINDI HỌC THUẬT · 180 NGÀY · A0 → B1
              </span>
            </div>

            <p className="font-devanagari text-xl sm:text-2xl text-[#3f3f46]">
              नमस्ते — हिंदी सीखने का व्यवस्थित मार्ग
            </p>

            <h1 className="font-serif-academic text-3xl sm:text-5xl font-bold tracking-tight text-[#111111] leading-[1.12]">
              Học Tiếng Hindi Bài Bản Từ Con Số 0 Đến Giao Tiếp &amp; Đọc Hiểu B1
            </h1>

            <p className="text-base sm:text-[17px] text-[#3f3f46] leading-relaxed max-w-2xl">
              Namaste 90 là giáo trình tự học tiếng Hindi toàn diện thiết kế riêng cho người Việt —
              giải quyết tận gốc 3 rào cản lớn nhất là chữ viết Devanagari, phát âm bật hơi–uốn lưỡi
              và trật tự câu ngược SOV chỉ với nhịp học kỷ luật <strong>60 phút mỗi ngày</strong>.
            </p>

            <div className="flex flex-wrap items-center gap-3 pt-2">
              <Link
                to={hasProgress ? `/lessons/${nextLesson.id}` : "/lessons/l1"}
                className="btn-ink px-5 py-3 text-xs font-mono-academic uppercase tracking-wider inline-flex items-center gap-2 min-h-[46px]"
              >
                <BookOpen className="w-4 h-4" />
                <span>
                  {hasProgress
                    ? `Tiếp tục Bài ${nextLesson.number} (Ngày ${String(currentDayNumber).padStart(2, "0")})`
                    : "Bắt đầu Bài 01 ngay"}
                </span>
                <ArrowRight className="w-3.5 h-3.5" />
              </Link>

              <Link
                to="/dashboard"
                className="btn-outline-ink px-5 py-3 text-xs font-mono-academic uppercase tracking-wider inline-flex items-center gap-2 min-h-[46px]"
              >
                <Grid2X2 className="w-4 h-4" />
                <span>Mở Lộ trình 180 ngày</span>
              </Link>

              <a
                href="#cach-hoc-hieu-qua"
                className="px-3 py-3 text-xs font-mono-academic uppercase tracking-wider text-[#3f3f46] hover:text-[#111111] inline-flex items-center gap-1.5 min-h-[46px] underline underline-offset-4"
              >
                <span>Cách học hiệu quả</span>
                <ArrowDown className="w-3.5 h-3.5" />
              </a>
            </div>
          </div>

          {/* Right Monograph Callout Box */}
          <div className="lg:col-span-4 border-2 border-[#111111] bg-[#fafafa] p-5 sm:p-6 space-y-4">
            <p className="font-mono-academic text-[11px] uppercase tracking-widest text-[#52525b] border-b border-[#d4d4d8] pb-2">
              CHUẨN ĐẦU RA SAU 180 NGÀY
            </p>
            <ul className="space-y-2.5 text-sm text-[#27272a]">
              <li className="flex items-start gap-2.5">
                <span className="font-mono-academic text-xs font-bold text-[#111111] pt-0.5">01.</span>
                <span>Đọc viết trực tiếp chữ Devanagari không cần phiên âm Latinh.</span>
              </li>
              <li className="flex items-start gap-2.5">
                <span className="font-mono-academic text-xs font-bold text-[#111111] pt-0.5">02.</span>
                <span>Làm chủ toàn bộ khung ngữ pháp từ A0 đến B1: Tác cách ने, Giả định, Sai khiến và Bị động.</span>
              </li>
              <li className="flex items-start gap-2.5">
                <span className="font-mono-academic text-xs font-bold text-[#111111] pt-0.5">03.</span>
                <span>Giao tiếp tự tin trong 8 tình huống thực tế và đọc hiểu văn bản văn hóa, tin tức Hindi.</span>
              </li>
            </ul>
          </div>
        </div>

        {/* 4-Column Academic Specification Ledger */}
        <div className="grid grid-cols-2 lg:grid-cols-4 border-t border-l border-[#111111]">
          <div className="border-r border-b border-[#111111] p-4 sm:p-5 bg-white">
            <p className="font-mono-academic text-[11px] uppercase tracking-wider text-[#52525b]">
              Tổng thời lượng
            </p>
            <p className="font-serif-academic text-2xl sm:text-3xl font-bold mt-1 tabular-nums">
              180 Ngày
            </p>
            <p className="text-xs text-[#3f3f46] mt-1">2 Tập · 12 Chặng · 60 phút/ngày</p>
          </div>

          <div className="border-r border-b border-[#111111] p-4 sm:p-5 bg-white">
            <p className="font-mono-academic text-[11px] uppercase tracking-wider text-[#52525b]">
              Giáo trình lõi
            </p>
            <p className="font-serif-academic text-2xl sm:text-3xl font-bold mt-1 tabular-nums">
              {LESSONS.length} Bài học
            </p>
            <p className="text-xs text-[#3f3f46] mt-1">
              {totalExamples} mẫu câu · {totalExercises} bài tập
            </p>
          </div>

          <div className="border-r border-b border-[#111111] p-4 sm:p-5 bg-white">
            <p className="font-mono-academic text-[11px] uppercase tracking-wider text-[#52525b]">
              Kho từ vựng SM-2
            </p>
            <p className="font-serif-academic text-2xl sm:text-3xl font-bold mt-1 tabular-nums">
              {VOCAB_CARDS.length} Từ
            </p>
            <p className="text-xs text-[#3f3f46] mt-1">Kèm âm thanh, giống [m.]/[f.] &amp; [N]</p>
          </div>

          <div className="border-r border-b border-[#111111] p-4 sm:p-5 bg-white">
            <p className="font-mono-academic text-[11px] uppercase tracking-wider text-[#52525b]">
              Đọc hiểu &amp; Thực chiến
            </p>
            <p className="font-serif-academic text-2xl sm:text-3xl font-bold mt-1 tabular-nums">
              {READINGS.length} + {COMMUNICATION_SCENARIOS.length}
            </p>
            <p className="text-xs text-[#3f3f46] mt-1">
              {FSI_DRILLS.length} bài FSI · {CHECKPOINTS.length} kỳ thi chặng
            </p>
          </div>
        </div>
      </section>

      {/* SECTION I: ABOUT THE HINDI LANGUAGE — IMPORTANCE & HISTORY */}
      <section id="ve-tieng-hindi" className="space-y-8 scroll-mt-24">
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
          <div className="lg:col-span-7 space-y-3">
            <p className="font-mono-academic text-xs uppercase tracking-[0.16em] text-[#52525b]">
              PHẦN I · TỔNG QUAN VỀ TIẾNG HINDI
            </p>
            <h2 className="font-serif-academic text-2xl sm:text-3xl font-bold leading-snug">
              Vì Sao Nên Học Tiếng Hindi? Tầm Quan Trọng &amp; Dòng Chảy Hơn 3.000 Năm Lịch Sử
            </h2>
            <p className="text-sm sm:text-[15px] text-[#3f3f46] leading-relaxed">
              Tiếng Hindi (<span className="font-devanagari text-base font-semibold text-[#111111]">हिन्दी</span>)
              thuộc nhánh Ấn–Aryan của ngữ hệ Ấn–Âu, được viết bằng hệ chữ{" "}
              <strong>Devanagari</strong> (<span className="font-devanagari text-base text-[#111111]">देवनागरी</span>{" "}
              — &ldquo;chữ viết của thành phố chư thiên&rdquo;). Khác với cảm giác &ldquo;khó tiếp cận&rdquo; ban đầu,
              Devanagari là một trong những hệ chữ ngữ âm khoa học và nhất quán nhất thế giới: nắm vững
              quy luật 46 ký tự và dấu nguyên âm là bạn có thể đọc chính xác hầu hết mọi văn bản tiếng Hindi.
            </p>
          </div>

          <div className="lg:col-span-5 border border-[#111111] bg-[#fafafa] p-5 space-y-2.5">
            <p className="font-mono-academic text-[11px] uppercase tracking-widest text-[#52525b]">
              SỰ GẦN GŨI BẤT NGỜ VỚI NGƯỜI VIỆT
            </p>
            <p className="text-sm text-[#27272a] leading-relaxed">
              Nhiều khái niệm văn hóa, triết học và Phật giáo quen thuộc trong đời sống Việt Nam chia
              sẻ chung cội nguồn Phạn ngữ với tiếng Hindi như{" "}
              <span className="font-devanagari font-semibold">नमस्ते</span> (namaste),{" "}
              <span className="font-devanagari font-semibold">गुरु</span> (guru — bậc thầy),{" "}
              <span className="font-devanagari font-semibold">योग</span> (yoga),{" "}
              <span className="font-devanagari font-semibold">धर्म</span> (dharma — đạo/pháp) hay{" "}
              <span className="font-devanagari font-semibold">कर्म</span> (karma — nghiệp).
            </p>
          </div>
        </div>

        {/* Importance Grid */}
        <div className="space-y-3">
          <div className="flex items-center gap-2 font-mono-academic text-xs uppercase tracking-widest text-[#111111] font-semibold">
            <Globe2 className="w-4 h-4 stroke-[1.75]" />
            <span>Tầm quan trọng của tiếng Hindi trong thế giới đương đại</span>
          </div>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 border-t border-l border-[#111111]">
            {HINDI_IMPORTANCE.map((item) => (
              <article
                key={item.stat}
                className="border-r border-b border-[#111111] bg-white p-5 space-y-2"
              >
                <p className="font-mono-academic text-xs uppercase tracking-wider bg-[#111111] text-white inline-block px-2 py-0.5 tabular-nums">
                  {item.stat}
                </p>
                <h3 className="font-serif-academic text-base font-bold text-[#111111] leading-snug">
                  {item.label}
                </h3>
                <p className="text-xs sm:text-[13px] text-[#3f3f46] leading-relaxed">
                  {item.detail}
                </p>
              </article>
            ))}
          </div>
        </div>

        {/* Historical Timeline */}
        <div className="border-2 border-[#111111] bg-white">
          <div className="px-5 py-3.5 border-b border-[#111111] bg-[#fafafa] flex flex-wrap items-center justify-between gap-2">
            <div className="flex items-center gap-2 font-mono-academic text-xs uppercase tracking-widest font-semibold text-[#111111]">
              <History className="w-4 h-4 stroke-[1.75]" />
              <span>Lịch sử hình thành &amp; phát triển tiếng Hindi (4 giai đoạn)</span>
            </div>
            <span className="font-mono-academic text-[11px] text-[#52525b]">
              SANSKRIT → PRAKRIT → HINDUSTANI → HIỆN ĐẠI
            </span>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 divide-y md:divide-y-0 md:divide-x divide-[#d4d4d8]">
            {HINDI_HISTORY.map((step, idx) => (
              <div key={step.stage} className="p-5 space-y-2">
                <div className="flex items-center justify-between gap-2 font-mono-academic text-[11px]">
                  <span className="font-bold text-[#111111]">0{idx + 1} · {step.stage}</span>
                </div>
                <p className="font-mono-academic text-[11px] text-[#52525b] tabular-nums">
                  {step.era}
                </p>
                <h3 className="font-serif-academic text-base font-bold text-[#111111] leading-snug">
                  {step.name}
                </h3>
                <p className="text-xs sm:text-[13px] text-[#3f3f46] leading-relaxed">
                  {step.desc}
                </p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* SECTION II: CURRICULUM ARCHITECTURE (2 VOLUMES · 12 PHASES) */}
      <section className="space-y-6">
        <div className="academic-rule-double" />
        <div className="flex flex-col md:flex-row md:items-end justify-between gap-4">
          <div className="space-y-1.5 max-w-2xl">
            <p className="font-mono-academic text-xs uppercase tracking-[0.16em] text-[#52525b]">
              PHẦN II · KIẾN TRÚC CHƯƠNG TRÌNH HỌC
            </p>
            <h2 className="font-serif-academic text-2xl sm:text-3xl font-bold">
              Lộ Trình 2 Tập Học Thuật · 12 Chặng Liên Hoàn
            </h2>
            <p className="text-sm text-[#3f3f46] leading-relaxed">
              Mỗi chặng kéo dài đúng 15 ngày gồm 4 bài giảng trọng tâm, bài đọc văn hóa tương ứng,
              bài khoan phản xạ FSI và khép lại bằng 1 Kỳ thi Chặng chuẩn hóa.
            </p>
          </div>

          {/* Track Switcher */}
          <div className="inline-flex border border-[#111111] bg-white self-start md:self-auto shrink-0">
            <button
              type="button"
              onClick={() => setActiveTrack(1)}
              className={`px-4 py-2.5 text-xs font-mono-academic uppercase tracking-wider min-h-[42px] cursor-pointer transition-colors ${activeTrack === 1
                ? "bg-[#111111] text-white"
                : "bg-white text-[#111111] hover:bg-[#fafafa]"
                }`}
            >
              Tập I · A0→A2 (Ngày 1–90)
            </button>
            <button
              type="button"
              onClick={() => setActiveTrack(2)}
              className={`px-4 py-2.5 text-xs font-mono-academic uppercase tracking-wider min-h-[42px] border-l border-[#111111] cursor-pointer transition-colors ${activeTrack === 2
                ? "bg-[#111111] text-white"
                : "bg-white text-[#111111] hover:bg-[#fafafa]"
                }`}
            >
              Tập II · A2→B1 (Ngày 91–180)
            </button>
          </div>
        </div>

        {/* Volume Overview Banner */}
        <div className="border-2 border-[#111111] bg-[#fafafa] p-5 sm:p-6 flex flex-col md:flex-row md:items-center justify-between gap-4">
          <div className="space-y-1 max-w-3xl">
            <p className="font-mono-academic text-[11px] uppercase tracking-widest text-[#52525b]">
              {activeTrack === 1
                ? "TẬP I · NỀN TẢNG VỮNG CHẮC (CHẶNG I – VI · BÀI 01 – 24)"
                : "TẬP II · CHUYÊN SÂU & TỰ NHIÊN (CHẶNG VII – XII · BÀI 25 – 48)"}
            </p>
            <h3 className="font-serif-academic text-xl font-bold text-[#111111]">
              {activeTrack === 1
                ? "Đọc viết Devanagari thành thạo, nắm chắc hệ thì cơ bản và giao tiếp đời sống A2"
                : "Làm chủ ngữ pháp bậc cao, sắc thái diễn đạt bản xứ và đọc hiểu tin tức B1"}
            </h3>
            <p className="text-sm text-[#3f3f46] leading-relaxed">
              {activeTrack === 1
                ? "Xây nền chữ viết, ngữ âm bật hơi–uốn lưỡi, trật tự SOV, cách xiên, sở hữu, chủ ngữ को, cửa ải quá khứ ने, số đếm 0–100, đồng hồ Ấn Độ và câu phức J-Series."
                : "Mở rộng sang Thức Giả định, Thì Phỏng đoán, 4 thì Hoàn thành, Phân từ hiện tại/quá khứ, Động từ sai khiến 2 tầng (-आना/-वाना), Thể Bị động và văn phong báo chí."}
            </p>
          </div>
          <Link
            to={activeTrack === 1 ? "/lessons/l1" : "/lessons/l25"}
            className="btn-ink px-4 py-2.5 text-xs font-mono-academic uppercase tracking-wider inline-flex items-center gap-2 min-h-[44px] shrink-0 self-start md:self-center"
          >
            <span>{activeTrack === 1 ? "Mở Bài 01" : "Mở Bài 25"}</span>
            <ArrowRight className="w-3.5 h-3.5" />
          </Link>
        </div>

        {/* 6 Phases Grid for Active Track */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {trackPhases.map((phase) => (
            <div
              key={phase.id}
              className="border border-[#111111] bg-white p-5 flex flex-col justify-between gap-4 hover:bg-[#fafafa] transition-colors"
            >
              <div className="space-y-2">
                <div className="flex items-center justify-between gap-2 font-mono-academic text-[11px] uppercase tracking-wider text-[#52525b]">
                  <span className="bg-[#111111] text-white px-2 py-0.5 font-semibold">
                    CHẶNG {phase.roman}
                  </span>
                  <span>{phase.days}</span>
                </div>
                <h3 className="font-serif-academic text-lg font-bold text-[#111111] leading-snug">
                  {phase.title}
                </h3>
                <p className="text-xs sm:text-[13px] text-[#3f3f46] leading-relaxed">
                  {phase.goal}
                </p>
              </div>
              <div className="pt-3 border-t border-[#e4e4e7] flex items-center justify-between">
                <span className="font-mono-academic text-[11px] text-[#52525b]">
                  4 bài học · 1 kỳ thi
                </span>
                <Link
                  to={`/lessons/${firstLessonOfPhase(phase.id)}`}
                  className="font-mono-academic text-xs uppercase tracking-wider text-[#111111] hover:underline underline-offset-4 inline-flex items-center gap-1"
                >
                  <span>Xem chặng</span>
                  <ArrowRight className="w-3 h-3" />
                </Link>
              </div>
            </div>
          ))}
        </div>
      </section>

      {/* SECTION III: 6 INTEGRATED LEARNING MODULES */}
      <section className="space-y-6">
        <div className="academic-rule-double" />
        <div className="space-y-1.5 max-w-2xl">
          <p className="font-mono-academic text-xs uppercase tracking-[0.16em] text-[#52525b]">
            PHẦN III · HỆ SINH THÁI HỌC LIỆU
          </p>
          <h2 className="font-serif-academic text-2xl sm:text-3xl font-bold">
            6 Học Phần Liên Kết Chặt Chẽ Trong Một Nền Tảng
          </h2>
          <p className="text-sm text-[#3f3f46] leading-relaxed">
            Mỗi kỹ năng Nghe – Nói – Đọc – Viết – Ngữ pháp – Từ vựng đều có không gian luyện tập
            chuyên biệt và đồng bộ với giáo án từng ngày.
          </p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 border-t border-l border-[#111111]">
          {modules.map((mod) => {
            const Icon = mod.icon;
            return (
              <Link
                key={mod.numeral}
                to={mod.to}
                className="border-r border-b border-[#111111] bg-white p-5 sm:p-6 flex flex-col justify-between gap-4 hover:bg-[#111111] hover:text-white transition-colors duration-150 group"
              >
                <div className="space-y-2.5">
                  <div className="flex items-center justify-between">
                    <span className="font-mono-academic text-xs uppercase tracking-widest opacity-70">
                      HỌC PHẦN {mod.numeral}
                    </span>
                    <Icon className="w-4 h-4 stroke-[1.75] opacity-80" />
                  </div>
                  <h3 className="font-serif-academic text-xl font-bold leading-snug">
                    {mod.title}
                  </h3>
                  <p className="font-mono-academic text-[11px] opacity-75">{mod.meta}</p>
                  <p className="text-xs sm:text-[13px] leading-relaxed opacity-85">{mod.desc}</p>
                </div>
                <span className="font-mono-academic text-xs uppercase tracking-wider inline-flex items-center gap-1.5 pt-2">
                  <span>Khám phá học phần</span>
                  <ArrowRight className="w-3.5 h-3.5 transition-transform duration-150 group-hover:translate-x-0.5" />
                </span>
              </Link>
            );
          })}
        </div>
      </section>

      {/* SECTION IV: HOW TO STUDY EFFECTIVELY */}
      <section id="cach-hoc-hieu-qua" className="space-y-8 scroll-mt-24">
        <div className="academic-rule-double" />

        <div className="flex flex-col md:flex-row md:items-end justify-between gap-4">
          <div className="space-y-1.5 max-w-2xl">
            <p className="font-mono-academic text-xs uppercase tracking-[0.16em] text-[#52525b]">
              PHẦN IV · PHƯƠNG PHÁP HỌC HIỆU QUẢ
            </p>
            <h2 className="font-serif-academic text-2xl sm:text-3xl font-bold">
              Công Thức 60 Phút Mỗi Ngày &amp; 5 Nguyên Tắc Vàng
            </h2>
            <p className="text-sm text-[#3f3f46] leading-relaxed">
              Học ngoại ngữ hiệu quả không nằm ở việc học dồn 4 tiếng vào cuối tuần, mà ở sự đều đặn
              60 phút mỗi ngày theo đúng trình tự kích hoạt não bộ từ đầu vào (Input) sang phản xạ
              đầu ra (Output).
            </p>
          </div>

          <Link
            to="/timer"
            className="btn-ink px-4 py-2.5 text-xs font-mono-academic uppercase tracking-wider inline-flex items-center gap-2 min-h-[44px] self-start md:self-auto shrink-0"
          >
            <Clock className="w-4 h-4" />
            <span>Mở Đồng hồ 60 phút</span>
          </Link>
        </div>

        {/* Visual 60-Minute Proportional Timeline */}
        <div className="border-2 border-[#111111] bg-white">
          <div className="px-5 py-3.5 border-b border-[#111111] bg-[#fafafa] flex flex-wrap items-center justify-between gap-2">
            <span className="font-mono-academic text-xs uppercase tracking-widest font-semibold text-[#111111]">
              CẤU TRÚC PHIÊN HỌC 60 PHÚT (15 · 20 · 15 · 10)
            </span>
            <span className="font-mono-academic text-[11px] text-[#52525b]">
              TỔNG CỘNG: 60 PHÚT / NGÀY
            </span>
          </div>

          {/* Proportional Bar (Desktop) */}
          <div className="hidden md:flex border-b border-[#111111] bg-[#111111] text-white font-mono-academic text-xs">
            {DAILY_RHYTHM.map((b, idx) => (
              <div
                key={b.numeral}
                className={`${b.widthClass} px-4 py-2 flex items-center justify-between ${idx > 0 ? "border-l border-[#3f3f46]" : ""
                  }`}
              >
                <span>KHUNG {b.numeral}</span>
                <span className="tabular-nums font-semibold">{b.minutes}p</span>
              </div>
            ))}
          </div>

          {/* 4 Rhythm Cards */}
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 divide-y md:divide-y-0 md:divide-x divide-[#d4d4d8]">
            {DAILY_RHYTHM.map((b) => (
              <div key={b.numeral} className="p-5 flex flex-col justify-between gap-4">
                <div className="space-y-2">
                  <div className="flex items-center justify-between">
                    <span className="font-mono-academic text-xs font-bold border border-[#111111] px-2 py-0.5">
                      KHUNG {b.numeral}
                    </span>
                    <span className="font-mono-academic text-sm font-bold tabular-nums">
                      {b.minutes} phút
                    </span>
                  </div>
                  <h3 className="font-serif-academic text-lg font-bold text-[#111111]">
                    {b.title}
                  </h3>
                  <p className="text-xs sm:text-[13px] text-[#27272a] leading-relaxed">
                    {b.summary}
                  </p>
                  <p className="text-xs text-[#52525b] border-l-2 border-[#111111] pl-2.5 leading-relaxed">
                    {b.why}
                  </p>
                </div>

                <Link
                  to={b.to}
                  className="font-mono-academic text-xs uppercase tracking-wider text-[#111111] hover:underline underline-offset-4 inline-flex items-center gap-1 pt-1"
                >
                  <span>{b.cta}</span>
                  <ArrowRight className="w-3 h-3" />
                </Link>
              </div>
            ))}
          </div>
        </div>

        {/* 5 Golden Principles for Vietnamese Learners */}
        <div className="space-y-4">
          <h3 className="font-serif-academic text-xl sm:text-2xl font-bold">
            5 Nguyên Tắc Vàng Khi Tự Học Tiếng Hindi (Cho Người Việt)
          </h3>

          <div className="border-t-2 border-[#111111] divide-y divide-[#d4d4d8]">
            {STUDY_PRINCIPLES.map((rule) => (
              <article
                key={rule.num}
                className="py-5 grid grid-cols-1 md:grid-cols-12 gap-3 md:gap-6 items-start"
              >
                <div className="md:col-span-4 flex items-baseline gap-3">
                  <span className="font-mono-academic text-2xl font-bold text-[#111111] tabular-nums shrink-0">
                    {rule.num}
                  </span>
                  <div>
                    <p className="font-mono-academic text-[10px] uppercase tracking-widest text-[#52525b]">
                      {rule.tag}
                    </p>
                    <h4 className="font-serif-academic text-lg font-bold text-[#111111] mt-0.5 leading-snug">
                      {rule.title}
                    </h4>
                  </div>
                </div>
                <p className="md:col-span-8 text-sm text-[#3f3f46] leading-relaxed">
                  {rule.body}
                </p>
              </article>
            ))}
          </div>
        </div>
      </section>

      {/* SECTION IV: QUICK-START 3-STEP ACTION BOX */}
      <section className="border-2 border-[#111111] bg-[#111111] text-white p-6 sm:p-8 space-y-6">
        <div className="flex flex-col md:flex-row md:items-end justify-between gap-4 border-b border-[#3f3f46] pb-5">
          <div className="space-y-1.5">
            <p className="font-mono-academic text-xs uppercase tracking-[0.16em] text-[#a1a1aa]">
              BẮT ĐẦU NGAY HÔM NAY · 3 BƯỚC KHỞI ĐỘNG
            </p>
            <h2 className="font-serif-academic text-2xl sm:text-3xl font-bold text-white">
              Sẵn Sàng Cho Ngày 01 Của Hành Trình 180 Ngày?
            </h2>
          </div>
          <Link
            to="/dashboard"
            className="px-5 py-3 bg-white text-[#111111] font-mono-academic text-xs uppercase tracking-wider font-semibold inline-flex items-center gap-2 hover:bg-[#e4e4e7] transition-colors min-h-[44px] self-start md:self-auto shrink-0"
          >
            <span>Vào bảng Lộ trình cá nhân</span>
            <ArrowRight className="w-3.5 h-3.5" />
          </Link>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          <Link
            to="/devanagari"
            className="border border-[#3f3f46] p-4 hover:border-white transition-colors space-y-2 block"
          >
            <div className="flex items-center justify-between font-mono-academic text-xs text-[#a1a1aa]">
              <span>BƯỚC 01</span>
              <PenTool className="w-4 h-4" />
            </div>
            <h3 className="font-serif-academic text-lg font-bold text-white">
              Làm quen 13 nguyên âm Devanagari
            </h3>
            <p className="text-xs text-[#d4d4d8] leading-relaxed">
              Nghe phát âm chuẩn và tập viết tay 5 chữ đầu tiên trên bảng Canvas trong 15 phút.
            </p>
          </Link>

          <Link
            to="/lessons/l1"
            className="border border-[#3f3f46] p-4 hover:border-white transition-colors space-y-2 block"
          >
            <div className="flex items-center justify-between font-mono-academic text-xs text-[#a1a1aa]">
              <span>BƯỚC 02</span>
              <BookOpen className="w-4 h-4" />
            </div>
            <h3 className="font-serif-academic text-lg font-bold text-white">
              Học Bài 01 &amp; Làm bài tập
            </h3>
            <p className="text-xs text-[#d4d4d8] leading-relaxed">
              Xem bài giảng khẩu hình, luyện Shadowing 4 câu mẫu và hoàn thành bài tập hiểu bài.
            </p>
          </Link>

          <Link
            to="/timer"
            className="border border-[#3f3f46] p-4 hover:border-white transition-colors space-y-2 block"
          >
            <div className="flex items-center justify-between font-mono-academic text-xs text-[#a1a1aa]">
              <span>BƯỚC 03</span>
              <Clock className="w-4 h-4" />
            </div>
            <h3 className="font-serif-academic text-lg font-bold text-white">
              Bật Đồng hồ &amp; Chốt tiến độ
            </h3>
            <p className="text-xs text-[#d4d4d8] leading-relaxed">
              Duy trì nhịp 60 phút hằng ngày, ôn thẻ SM-2 và thu âm đối chiếu mỗi Chủ Nhật.
            </p>
          </Link>
        </div>
      </section>
    </div>
  );
};
