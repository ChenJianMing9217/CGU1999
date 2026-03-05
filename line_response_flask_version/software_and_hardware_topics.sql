-- phpMyAdmin SQL Dump
-- version 4.9.1
-- https://www.phpmyadmin.net/
--
-- 主機： localhost
-- 產生時間： 
-- 伺服器版本： 8.0.17
-- PHP 版本： 7.3.10

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
SET AUTOCOMMIT = 0;
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- 資料庫： `software_and_hardware_topics`
--

-- --------------------------------------------------------

--
-- 資料表結構 `all_msg`
--

CREATE TABLE `all_msg` (
  `ID` int(10) NOT NULL,
  `classID` int(10) NOT NULL,
  `content` varchar(500) COLLATE utf8mb4_general_ci NOT NULL,
  `time` varchar(20) COLLATE utf8mb4_general_ci NOT NULL,
  `keyword1` int(10) NOT NULL,
  `keyword2` int(10) NOT NULL,
  `keyword3` int(10) NOT NULL,
  `msgID` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci DEFAULT NULL,
  `finish` varchar(20) COLLATE utf8mb4_general_ci NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- 傾印資料表的資料 `all_msg`
--

INSERT INTO `all_msg` (`ID`, `classID`, `content`, `time`, `keyword1`, `keyword2`, `keyword3`, `msgID`, `finish`) VALUES
(27, 1, '地點:據德樓\r\n樓層:七樓\r\n房號:宿舍公共空間\r\n詳細狀況:洗衣機壞了\r\n', '24/09/03/13:23:35', 6, 4, 54, '', ''),
(30, 1, '地點:據德樓\r\n樓層:三樓\r\n房號:10號\r\n詳細狀況:馬桶壞了\r\n', '24/09/05/17:24:08', 6, 53, 55, '', ''),
(32, 2, '店名:四海遊龍\n詳細狀況:玉米濃湯味道酸', '24/09/05/18:10:49', 61, 62, 63, '', '✔'),
(40, 1, '地點:據德樓\n樓層:七樓\n房號:24號\n詳細狀況:房間門把壞了', '24/09/25/20:00:01', 6, 42, 74, '527533133240467618', ''),
(44, 1, '地點:據德樓\n樓層:12樓\n房號:宿舍公共空間\n詳細狀況:洗衣機壞了', '24/09/28/20:42:15', 6, 4, 57, '', ''),
(45, 1, '地點:據德樓\n樓層:四樓\n房號:27號\n詳細狀況:天花板掉下來了', '24/09/28/20:46:13', 77, 33, 78, '', ''),
(46, 4, '課程:計算機概論\n地點:管理大樓0602教室', '24/09/28/20:54:54', 79, 80, 81, '', ''),
(47, 5, '地點:圖書館無障礙廁所\n詳細狀況:一直沒有人打掃', '24/09/28/20:57:24', 88, 83, 89, '', ''),
(48, 4, '學校信箱塞了好多一模一樣的垃圾信', '24/09/28/21:04:12', 90, 91, 92, '', ''),
(49, 1, '地點:據德樓\n樓層:三樓\n房號:宿舍公共空間\n詳細狀況:洗衣機壞了', '24/10/24/22:20:02', 6, 4, 54, '', ''),
(50, 1, '地點:據德樓\n樓層:七樓\n房號:宿舍公共空間\n詳細狀況:洗衣機壞了', '24/10/26/20:48:08', 6, 4, 54, '', ''),
(51, 1, '地點:據德樓\n樓層:十樓\n房號:3號\n詳細狀況:沒熱水', '24/10/30/20:14:11', 6, 93, 94, '', ''),
(52, 1, '地點:明德樓\n樓層:十樓\n房號:宿舍公共空間\n詳細狀況:沒有熱水供應', '24/10/30/20:21:07', 77, 95, 96, '', ''),
(53, 1, '地點:明德樓\n樓層:八樓\n房號:20號\n詳細狀況:沒有熱水', '24/10/31/21:35:02', 66, 71, 97, '', ''),
(54, 1, '地點:據德樓\n樓層:七樓\n房號:20號\n詳細狀況:網路故障', '24/11/02/16:33:29', 6, 42, 98, '', ''),
(55, 1, '地點:明德樓\n樓層:七樓\n房號:10號\n詳細狀況:沒有熱水', '24/11/04/00:51:00', 66, 42, 99, '', ''),
(56, 1, '【學生住宿類】\n地點:蘊德樓\n樓層:一樓\n房號:2號房\n詳細狀況:熱水沒有穩定，從去年9月份開始就出現問題。', '24/11/05/17:26:37', 1, 2, 3, '', ''),
(57, 1, '【學生住宿類】\n地點:明德樓\n樓層:12樓\n房號:3號\n詳細狀況:冷氣壞了，需要維修', '24/11/05/19:36:22', 1, 2, 3, '', ''),
(58, 1, '【學生住宿類】\n地點:明德樓\n樓層:八樓\n房號:23號\n詳細狀況:沒有熱水', '24/11/11/21:35:01', 1, 2, 3, '', ''),
(59, 1, '【學生住宿類】\n地點:明德樓\n樓層:七樓\n房號:24\n詳細狀況:沒有熱水', '24/11/11/21:37:01', 1, 2, 3, '', ''),
(60, 1, '【學生住宿類】\n地點:據德樓\n樓層:七樓\n房號:宿舍公共空間\n詳細狀況:洗衣機壞了', '24/11/11/21:40:35', 1, 2, 3, '', '');

-- --------------------------------------------------------

--
-- 資料表結構 `class`
--

CREATE TABLE `class` (
  `ID` int(10) NOT NULL,
  `class` varchar(10) COLLATE utf8mb4_general_ci NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- 傾印資料表的資料 `class`
--

INSERT INTO `class` (`ID`, `class`) VALUES
(1, '學生住宿類'),
(2, '總務類'),
(3, '生活輔導類'),
(4, '教務類'),
(5, '衛生保健類'),
(6, '資訊類');

-- --------------------------------------------------------

--
-- 資料表結構 `keyword`
--

CREATE TABLE `keyword` (
  `ID` int(10) NOT NULL,
  `keyword` varchar(10) COLLATE utf8mb4_general_ci NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- 傾印資料表的資料 `keyword`
--

INSERT INTO `keyword` (`ID`, `keyword`) VALUES
(1, '機車停車場'),
(2, '不便'),
(3, '遮雨棚'),
(4, '洗衣機'),
(5, '圖書館'),
(6, '據德樓'),
(7, '蚊子'),
(8, '自習室'),
(9, 'B1自習室'),
(10, '蚊子。'),
(11, '宿舍'),
(12, '洗衣'),
(13, '零錢'),
(14, 'dormitory'),
(15, 'laundry'),
(16, 'change'),
(17, '烘衣。'),
(18, '烘衣'),
(19, '門把手'),
(20, '旋鈕'),
(21, '主軸'),
(22, '損壞'),
(23, '斷裂。'),
(24, '數量'),
(25, '校車'),
(26, '不準時'),
(27, '守時。'),
(28, '水損壞'),
(29, '老化'),
(30, '安裝不當'),
(31, '安裝不良'),
(32, '水'),
(33, '天花板'),
(34, '油漆剝落'),
(35, '斷裂'),
(36, '數量不足'),
(37, '約定'),
(38, '數量太少。'),
(39, '數量少。'),
(40, '數量少'),
(41, '德樓'),
(42, '七樓'),
(43, '床位號碼A'),
(44, '24房'),
(45, '網路問題'),
(46, '遲到'),
(47, '晚上6點'),
(48, '公車常遲到'),
(49, '交通問題'),
(50, '公車'),
(51, '公車遲到'),
(52, '管院'),
(53, '三樓'),
(54, '壞了'),
(55, '馬桶壞了'),
(56, '冷氣'),
(57, '壞了。'),
(58, '學餐'),
(59, '電風扇'),
(60, '處理'),
(61, '玉米濃湯'),
(62, '酸'),
(63, '四海遊龍'),
(64, '一樓'),
(65, '房間桌燈壞了'),
(66, '明德樓'),
(67, '洗衣機壞了'),
(68, '蘊德樓'),
(69, '房間門把手壞了。'),
(70, '關鍵字:崇德樓'),
(71, '八樓'),
(72, '房間門把手'),
(73, '房間門把手壞了'),
(74, '房間門把壞了'),
(75, '房間門把壞了。'),
(76, '房間門把'),
(77, '地點'),
(78, '掉下來'),
(79, '計算機概論'),
(80, '管理大樓'),
(81, '教室。'),
(82, '關鍵字：圖書館、無障'),
(83, '無障礙廁所'),
(84, '打掃」。'),
(85, '關鍵字：圖書館、無障'),
(86, '\'隔開的結果是「圖書'),
(87, '關鍵字：圖書館、無障'),
(88, '關鍵字：圖書館'),
(89, '打掃'),
(90, '學校信箱'),
(91, '垃圾信'),
(92, '一模一樣'),
(93, '十樓'),
(94, '沒熱水'),
(95, '明德樓，樓層'),
(96, '十樓，狀況'),
(97, '熱水缺乏。'),
(98, '網路故障'),
(99, '熱水缺乏');

-- --------------------------------------------------------

--
-- 資料表結構 `login`
--

CREATE TABLE `login` (
  `code` varchar(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- 傾印資料表的資料 `login`
--

INSERT INTO `login` (`code`) VALUES
('1234');

--
-- 已傾印資料表的索引
--

--
-- 資料表索引 `all_msg`
--
ALTER TABLE `all_msg`
  ADD PRIMARY KEY (`ID`),
  ADD KEY `classID` (`classID`),
  ADD KEY `keyword1` (`keyword1`),
  ADD KEY `keyword2` (`keyword2`),
  ADD KEY `keyword3` (`keyword3`);

--
-- 資料表索引 `class`
--
ALTER TABLE `class`
  ADD PRIMARY KEY (`ID`);

--
-- 資料表索引 `keyword`
--
ALTER TABLE `keyword`
  ADD PRIMARY KEY (`ID`);

--
-- 在傾印的資料表使用自動遞增(AUTO_INCREMENT)
--

--
-- 使用資料表自動遞增(AUTO_INCREMENT) `all_msg`
--
ALTER TABLE `all_msg`
  MODIFY `ID` int(10) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=61;

--
-- 使用資料表自動遞增(AUTO_INCREMENT) `keyword`
--
ALTER TABLE `keyword`
  MODIFY `ID` int(10) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=100;

--
-- 已傾印資料表的限制式
--

--
-- 資料表的限制式 `all_msg`
--
ALTER TABLE `all_msg`
  ADD CONSTRAINT `all_msg_ibfk_1` FOREIGN KEY (`classID`) REFERENCES `class` (`ID`) ON DELETE CASCADE ON UPDATE CASCADE,
  ADD CONSTRAINT `all_msg_ibfk_2` FOREIGN KEY (`keyword1`) REFERENCES `keyword` (`ID`) ON DELETE CASCADE ON UPDATE CASCADE,
  ADD CONSTRAINT `all_msg_ibfk_3` FOREIGN KEY (`keyword2`) REFERENCES `keyword` (`ID`) ON DELETE CASCADE ON UPDATE CASCADE,
  ADD CONSTRAINT `all_msg_ibfk_4` FOREIGN KEY (`keyword3`) REFERENCES `keyword` (`ID`) ON DELETE CASCADE ON UPDATE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
