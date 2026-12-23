-- phpMyAdmin SQL Dump
-- version 5.2.0
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: 22 أبريل 2024 الساعة 22:56
-- إصدار الخادم: 10.4.27-MariaDB
-- PHP Version: 8.2.0

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `chatapp`
--

-- --------------------------------------------------------

--
-- بنية الجدول `messages`
--

CREATE TABLE `messages` (
  `msg_id` int(11) NOT NULL,
  `incoming_msg_id` int(255) NOT NULL,
  `outgoing_msg_id` int(255) NOT NULL,
  `msg` varchar(1000) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- إرجاع أو استيراد بيانات الجدول `messages`
--

INSERT INTO `messages` (`msg_id`, `incoming_msg_id`, `outgoing_msg_id`, `msg`) VALUES
(5, 1450017060, 911390215, 'اهلا دكتور احمد'),
(6, 911390215, 1450017060, 'hi , mohamed'),
(7, 1450017060, 911390215, 'كيف الحال'),
(8, 911390215, 1450017060, 'كله تحت الكنترول'),
(9, 223089235, 508375558, 'hii'),
(10, 223089235, 508375558, '77777'),
(11, 747941349, 640161882, 'اهلا انا محمد'),
(12, 640161882, 747941349, 'اهللا'),
(13, 1640254625, 1434374843, 'عااااااااامل ايييييييييييييه'),
(14, 1434374843, 1640254625, 'كلوووووو تماااااااااااااام'),
(15, 1640254625, 1434374843, 'hi'),
(16, 1640254625, 1434374843, 'hi'),
(17, 1640254625, 1434374843, 'hi'),
(18, 1640254625, 1434374843, 'hih'),
(19, 1640254625, 1434374843, 'h'),
(20, 1640254625, 1434374843, 'hi'),
(21, 1640254625, 1434374843, 'hi'),
(22, 1640254625, 1434374843, 'hi'),
(23, 1640254625, 1434374843, 'hi'),
(24, 1640254625, 1434374843, 'hi'),
(25, 1640254625, 1434374843, 'h'),
(26, 1640254625, 1434374843, 'h');

-- --------------------------------------------------------

--
-- بنية الجدول `users`
--

CREATE TABLE `users` (
  `user_id` int(11) NOT NULL,
  `unique_id` int(255) NOT NULL,
  `fname` varchar(255) NOT NULL,
  `lname` varchar(255) NOT NULL,
  `email` varchar(255) NOT NULL,
  `password` varchar(255) NOT NULL,
  `img` varchar(255) NOT NULL,
  `status` varchar(255) NOT NULL,
  `dr` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- إرجاع أو استيراد بيانات الجدول `users`
--

INSERT INTO `users` (`user_id`, `unique_id`, `fname`, `lname`, `email`, `password`, `img`, `status`, `dr`) VALUES
(1, 1644861468, 'ADMIN', 'ADMIN', 'vitalysis@gmail.com', 'e10adc3949ba59abbe56e057f20f883e', '1711742789lu.png', 'Active now', 'admin'),
(33, 1434374843, 'MO', 'MUSTAFA', 'mo@gmail.com', 'e10adc3949ba59abbe56e057f20f883e', '17117441221669753550199 (1).jpg', 'Offline now', 'user'),
(38, 267239812, 'DR Mohamed', 'Mohie', 'mohe@gmail.com', 'e10adc3949ba59abbe56e057f20f883e', '1713818837LOGOOO[Recovered].png', 'Offline now', 'Dr'),
(39, 906003573, 'DR Mohmed', 'EL-gamal', 'elgamal@gmail.com', 'e10adc3949ba59abbe56e057f20f883e', '1713818906Mohamed El-Gammal.png', 'Offline now', 'Dr'),
(40, 760775326, 'Abdulrahman', 'TareK', 'Abdulrahman@gmail.com', 'e10adc3949ba59abbe56e057f20f883e', '171381896511.jpg', 'Offline now', 'user');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `messages`
--
ALTER TABLE `messages`
  ADD PRIMARY KEY (`msg_id`);

--
-- Indexes for table `users`
--
ALTER TABLE `users`
  ADD PRIMARY KEY (`user_id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `messages`
--
ALTER TABLE `messages`
  MODIFY `msg_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=27;

--
-- AUTO_INCREMENT for table `users`
--
ALTER TABLE `users`
  MODIFY `user_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=41;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
