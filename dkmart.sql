-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Apr 12, 2025 at 06:32 AM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.0.30

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `dkmart`
--

-- --------------------------------------------------------

--
-- Table structure for table `cart`
--

CREATE TABLE `cart` (
  `id` int(11) NOT NULL,
  `product_id` int(11) DEFAULT NULL,
  `product_name` varchar(255) DEFAULT NULL,
  `price` decimal(10,2) DEFAULT NULL,
  `quantity` int(11) DEFAULT 1,
  `user_id` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `cart`
--

INSERT INTO `cart` (`id`, `product_id`, `product_name`, `price`, `quantity`, `user_id`) VALUES
(59, 5, 'Slim Fit V-Neck T-Shirt – Navy Blue', 550.00, 1, NULL),
(64, 10, 'Premium Black Satin Formal Shirt', 700.00, 4, 4),
(68, 5, 'Slim Fit V-Neck T-Shirt – Navy Blue', 550.00, 1, NULL);

-- --------------------------------------------------------

--
-- Table structure for table `categories`
--

CREATE TABLE `categories` (
  `cid` int(11) NOT NULL,
  `name` varchar(255) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `categories`
--

INSERT INTO `categories` (`cid`, `name`) VALUES
(1, 'Clothing'),
(2, 'Electronics'),
(3, 'Home & Kitchen');

-- --------------------------------------------------------

--
-- Table structure for table `logged_in_user`
--

CREATE TABLE `logged_in_user` (
  `user_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `payments`
--

CREATE TABLE `payments` (
  `id` int(11) NOT NULL,
  `total_amount` decimal(10,2) DEFAULT NULL,
  `payment_method` varchar(50) DEFAULT NULL,
  `payment_date` timestamp NOT NULL DEFAULT current_timestamp(),
  `full_name` varchar(255) NOT NULL,
  `address` text NOT NULL,
  `phone` varchar(15) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `payments`
--

INSERT INTO `payments` (`id`, `total_amount`, `payment_method`, `payment_date`, `full_name`, `address`, `phone`) VALUES
(4, 39999.00, 'UPI', '2025-04-01 02:43:44', 'Divit', '123', '12345'),
(5, 109387.00, 'UPI', '2025-04-01 03:50:34', 'Keshan Bhai', 'Charsi Fali', '696969696'),
(6, 109387.00, 'UPI', '2025-04-01 03:50:34', 'Keshan Bhai', 'Charsi Fali', '696969696'),
(7, 550.00, 'UPI', '2025-04-01 06:01:16', 'admin', 'admin', '1234567890'),
(8, 550.00, 'UPI', '2025-04-01 06:01:16', 'admin', 'admin', '1234567890'),
(9, 228776.00, 'UPI', '2025-04-02 04:41:22', 'yh8', 'iuhpuib', 'pkhbp[iu'),
(10, 228776.00, 'UPI', '2025-04-02 04:41:22', 'yh8', 'iuhpuib', 'pkhbp[iu'),
(12, 400.00, 'Wallet', '2025-04-09 16:13:02', 'the', 'the', '194791'),
(13, 400.00, 'Wallet', '2025-04-09 17:32:35', 'Divit', '123', '123'),
(14, 400.00, 'Wallet', '2025-04-09 17:48:20', '12', '12', '12'),
(15, 400.00, 'Wallet', '2025-04-09 17:51:14', '12', '12', '12'),
(16, 400.00, 'Wallet', '2025-04-09 18:00:02', '12', '12', '12'),
(18, 400.00, 'Wallet', '2025-04-10 05:35:47', 'the', 'the', 'tthe'),
(19, 400.00, 'Wallet', '2025-04-10 10:40:29', 't', 't', 't'),
(20, 550.00, 'Wallet', '2025-04-10 10:50:39', '11', '11', '11'),
(21, 400.00, 'Wallet', '2025-04-10 13:12:10', 'Divit', 'Kandivali', '8356868104'),
(26, 550.00, 'PayPal', '2025-04-10 15:24:38', 'Hello', 'c', '7894561231');

-- --------------------------------------------------------

--
-- Table structure for table `products`
--

CREATE TABLE `products` (
  `pid` int(11) NOT NULL,
  `cid` int(11) DEFAULT NULL,
  `scid` int(11) DEFAULT NULL,
  `product_name` varchar(255) NOT NULL,
  `image_url` varchar(255) DEFAULT NULL,
  `price` decimal(10,2) DEFAULT NULL,
  `stock` int(11) NOT NULL DEFAULT 0
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `products`
--

INSERT INTO `products` (`pid`, `cid`, `scid`, `product_name`, `image_url`, `price`, `stock`) VALUES
(4, 1, 1, 'Classic Cotton Crew Neck T-Shirt - Black ', 'F:\\Fashion\\Classic Cotton Crew Neck TShirt.jpg', 400.00, 50),
(5, 1, 1, 'Slim Fit V-Neck T-Shirt – Navy Blue', 'F:\\Fashion\\Slim Fit V-Neck TShirt.jpg', 550.00, 50),
(6, 1, 1, 'Graphic Printed Oversized T-Shirt – White', 'F:\\Fashion\\Graphic Printed Oversized TShirt.jpg', 629.00, 50),
(7, 1, 1, 'Striped Polo T-Shirt – Red & White', 'F:\\Fashion\\Striped Polo TShirt.jpg', 699.00, 50),
(8, 1, 1, 'Classic White Slim Fit Formal Shirt', 'F:\\Fashion\\Classic White Slim Fit Formal Shirt.jpg', 585.00, 50),
(9, 1, 1, 'Blue Striped Cotton Formal Shirt', 'F:\\Fashion\\Blue Striped Cotton Formal Shirt.jpg', 599.00, 50),
(10, 1, 1, 'Premium Black Satin Formal Shirt', 'F:\\Fashion\\Premium Black Satin Formal Shirt.jpg', 700.00, 50),
(11, 1, 1, 'Light Grey Textured Formal Shirt', 'F:\\Fashion\\Light Grey Textured Formal Shirt.jpg', 669.00, 50),
(12, 1, 1, 'Navy Blue Checkered Formal Shirt', 'F:\\Fashion\\Navy Blue Checkered Formal Shirt.jpg', 799.00, 50),
(13, 1, 1, 'Classic Blue Straight Fit Jeans', 'F:\\Fashion\\Classic Blue Straight Fit Jeans.jpg', 459.00, 50),
(14, 1, 1, 'Slim Fit Dark Denim Jeans', 'F:\\Fashion\\Slim Fit Dark Denim Jeans.jpg', 599.00, 50),
(15, 1, 1, 'Black Stretch Skinny Jeans', 'F:\\Fashion\\Black Stretch Skinny Jeans.jpg', 629.00, 50),
(16, 1, 1, 'Vintage Faded Bootcut Denim Jeans', 'F:\\Fashion\\Vintage Faded Bootcut Denim Jeans.jpg', 894.00, 50),
(17, 1, 1, 'Navy Blue Regular Fit Cotton Denim', 'F:\\Fashion\\Navy Blue Regular Fit Cotton Denim.jpg', 729.00, 50),
(18, 1, 2, 'Floral Print Maxi Dress – Summer Collection', 'F:\\Fashion\\Floral Print Maxi Dress.jpg', 671.00, 50),
(19, 1, 2, 'Elegant Satin Bodycon Dress – Wine Red', 'F:\\Fashion\\Elegant Satin Bodycon Dress.jpg', 899.00, 50),
(20, 1, 2, 'Casual Denim Shirt Dress – Light Blue', 'F:\\Fashion\\Casual Denim Shirt Dress.jpg', 929.00, 50),
(21, 1, 2, 'Boho Chic Off-Shoulder Dress – Beige', 'F:\\Fashion\\Boho Chic Off Shoulder Dress.jpg', 999.00, 50),
(22, 1, 2, 'A-Line Pleated Midi Dress – Pastel Pink', 'F:\\Fashion\\ALine Pleated Midi Dress.jpg', 799.00, 50),
(23, 1, 2, 'Classic White Cotton Crew Neck T-Shirt', 'F:\\Fashion\\Classic White Women Cotton Crew Neck TShirt.jpg', 595.00, 50),
(24, 1, 2, 'Floral Print V-Neck Chiffon Blouse', 'F:\\Fashion\\Floral Print V-Neck Chiffon Blouse.jpg', 769.00, 50),
(25, 1, 2, 'Ribbed Crop Top – Black', 'F:\\Fashion\\Ribbed Crop Top.jpg', 699.00, 50),
(26, 1, 2, 'Off-Shoulder Ruffled Blouse – Wine Red', 'F:\\Fashion\\Off-Shoulder Ruffled Blouse.jpg', 499.00, 50),
(27, 1, 2, 'Satin Wrap Peplum Top – Emerald Green', 'F:\\Fashion\\Satin Wrap Peplum Top.jpg', 649.00, 50),
(28, 1, 2, 'Striped Boat Neck Full-Sleeve Top', 'F:\\Fashion\\Striped Boat Neck Full Sleeve Top.jpg', 899.00, 50),
(29, 1, 2, 'Graphic Printed Boxy Fit T-Shirt – Lavender', 'F:\\Fashion\\Graphic Printed Boxy Fit TShirt.jpg', 629.00, 50),
(30, 1, 2, 'High-Waisted Skinny Jeans – Dark Blue', 'F:\\Fashion\\High Waisted Skinny Jeans.jpg', 599.00, 50),
(31, 1, 2, 'Wide-Leg Palazzo Pants – Beige', 'F:\\Fashion\\Wide Leg Palazzo Pants.jpg', 649.00, 50),
(32, 1, 2, 'Bootcut Denim Jeans – Vintage Blue', 'F:\\Fashion\\Women Bootcut Denim Jeans.jpg', 859.00, 50),
(33, 1, 2, 'Paperbag Waist Tapered Trousers – Olive Green', 'F:\\Fashion\\Paperbag Waist Tapered Trousers.jpg', 499.00, 50),
(34, 1, 2, 'Slim Fit Ankle-Length Jeggings – Black', 'F:\\Fashion\\Slim Fit Ankle Length Jeggings.jpg', 529.00, 50),
(35, 1, 2, 'Flared Bell-Bottom Jeans – Dark Indigo', 'F:\\Fashion\\Flared Bell-Bottom Jeans.jpg', 899.00, 50),
(36, 2, 3, 'Samsung Galaxy S25 Ultra', 'F:\\Electronics\\Phone\\Samsung Galaxy S25 Ultra.jpeg', 100000.00, 50),
(37, 2, 3, 'OnePlus 13', 'F:\\Electronics\\Phone\\OnePlus 13.jpeg', 29999.00, 50),
(38, 2, 3, 'Apple iPhone 16', 'F:\\Electronics\\Phone\\Apple iPhone 16.jpeg', 80000.00, 50),
(39, 2, 3, 'Google Pixel 9', 'F:\\Electronics\\Phone\\Google Pixel 9.jpeg', 70000.00, 50),
(40, 2, 3, 'iQOO Neo 10 Pro', 'F:\\Electronics\\Phone\\iQOO Neo 10 Pro.jpeg', 35000.00, 50),
(41, 2, 3, 'Samsung Galaxy M16 5G', 'F:\\Electronics\\Phone\\Samsung Galaxy M16 5G.jpeg', 11499.00, 50),
(42, 2, 4, 'Acer Aspire 5', 'F:\\Electronics\\Laptops\\Acer aspire 5.jpg', 39999.00, 50),
(43, 2, 4, 'HP 15s', 'F:\\Electronics\\Laptops\\HP 15s.jpg', 38499.00, 50),
(44, 2, 4, 'Asus VivoBook 14', 'F:\\Electronics\\Laptops\\Asus VivoBook 14.jpg', 29999.00, 50),
(45, 2, 4, 'Dell Inspiron 15 3511', 'F:\\Electronics\\Laptops\\Dell Inspiron 15 3511.jpg', 41999.00, 50),
(46, 2, 4, 'Apple MacBook Air M1', 'F:\\Electronics\\Laptops\\Apple MacBook Air M1.jpg', 74999.00, 50),
(47, 2, 4, 'Asus ZenBook 14', 'F:\\Electronics\\Laptops\\Asus ZenBook 14.jpg', 72499.00, 50),
(48, 2, 4, 'HP Pavilion x360', 'F:\\Electronics\\Laptops\\HP Pavilion x360.jpg', 69999.00, 50),
(49, 2, 4, 'Dell Inspiron 7420 2-in-1', 'F:\\Electronics\\Laptops\\Dell Inspiron 7420 2-in-1.jpg', 68999.00, 50),
(50, 2, 4, 'Asus ROG Strix G15', 'F:\\Electronics\\Laptops\\Asus ROG Strix G15.jpg', 124999.00, 50),
(51, 2, 4, 'Acer Predator Helios 300', 'F:\\Electronics\\Laptops\\Acer Predator Helios 300.jpg', 139999.00, 50),
(52, 2, 4, 'Apple MacBook Pro M2 (14-inch)', 'F:\\Electronics\\Laptops\\Apple MacBook Pro M2 (14-inch).jpg', 174999.00, 50),
(53, 2, 4, 'Dell XPS 15', 'F:\\Electronics\\Laptops\\Dell XPS 15.jpg', 189999.00, 50),
(54, 2, 5, 'Boat Rockerz 450', 'F:\\Electronics\\Audio and Sound\\Boat Rockerz 450.jpg', 1499.00, 50),
(55, 2, 5, 'Sony WH-CH510', 'F:\\Electronics\\Audio and Sound\\Sony WH-CH510.jpg', 4299.00, 50),
(56, 2, 5, 'JBL Tune 510BT', 'F:\\Electronics\\Audio and Sound\\JBL Tune 510BT.jpg', 3999.00, 50),
(57, 2, 5, 'Sennheiser HD 400s', 'F:\\Electronics\\Audio and Sound\\Sennheiser HD 400s.jpg', 6499.00, 50),
(58, 2, 5, 'Bose QuietComfort 45', 'F:\\Electronics\\Audio and Sound\\Bose QuietComfort 45.jpg', 31999.00, 50),
(59, 2, 5, 'Apple AirPods Pro 2', 'F:\\Electronics\\Audio and Sound\\Apple AirPods Pro 2.jpg', 24999.00, 50),
(60, 2, 5, 'Boat Airdopes 441', 'F:\\Electronics\\Audio and Sound\\Boat Airdopes 441.jpg', 1999.00, 50),
(61, 2, 5, 'Samsung Galaxy Buds 2', 'F:\\Electronics\\Audio and Sound\\Samsung Galaxy Buds 2.jpg', 7999.00, 50),
(62, 2, 5, 'JBL C100TWS', 'F:\\Electronics\\Audio and Sound\\JBL C100TWS.jpg', 3499.00, 50),
(63, 2, 5, 'Sony WF-1000XM4', 'F:\\Electronics\\Audio and Sound\\Sony WF-1000XM4.jpg', 19999.00, 50),
(64, 2, 5, 'Boat Stone 650', 'F:\\Electronics\\Audio and Sound\\Boat Stone 650.jpg', 2499.00, 50),
(65, 2, 5, 'JBL Flip 5', 'F:\\Electronics\\Audio and Sound\\JBL Flip 5.jpg', 6999.00, 50),
(66, 2, 5, 'Sony SRS-XB23', 'F:\\Electronics\\Audio and Sound\\Sony SRS-XB23.jpg', 7999.00, 50),
(67, 2, 5, 'Bose SoundLink Mini II', 'F:\\Electronics\\Audio and Sound\\Bose SoundLink Mini II.jpg', 15999.00, 50),
(68, 2, 5, 'Marshall Emberton', 'F:\\Electronics\\Audio and Sound\\Marshall Emberton.jpg', 12999.00, 50),
(69, 3, 6, 'Philips Mixer Grinder', 'F:\\Home & kitchen\\Kitchen\\Philips Mixer Grinder.jpg', 3499.00, 50),
(70, 3, 6, 'Prestige Induction Cooktop', 'F:\\Home & kitchen\\Kitchen\\Prestige Induction Cooktop.jpg', 2999.00, 50),
(71, 3, 6, 'Bajaj Electric Kettle', 'F:\\Home & kitchen\\Kitchen\\Bajaj Electric Kettle.jpg', 1599.00, 50),
(72, 3, 6, 'Morphy Richards Toaster', 'F:\\Home & kitchen\\Kitchen\\Morphy Richards Toaster.jpg', 1799.00, 50),
(73, 3, 6, 'Havells Sandwich Maker', 'F:\\Home & kitchen\\Kitchen\\Havells Sandwich Maker.jpg', 2499.00, 50),
(183, 3, 7, 'Wall Hanging Mirror', 'F:\\Home & kitchen\\Home\\Wall Hanging Mirror.jpg', 1299.00, 50),
(184, 3, 7, 'LED String Lights', 'F:\\Home & kitchen\\Home\\LED String Lights.jpg', 999.00, 50),
(185, 3, 7, 'Wooden Photo Frame Set', 'F:\\Home & kitchen\\Home\\Wooden Photo Frame Set.jpg', 1499.00, 50),
(186, 3, 7, 'Artificial Plant Set', 'F:\\Home & kitchen\\Home\\Artificial Plant Set.jpg', 1999.00, 50),
(187, 3, 7, 'Handmade Ceramic Vase', 'F:\\Home & kitchen\\Home\\Handmade Ceramic Vase.jpg', 2499.00, 50),
(188, 3, 8, 'Wooden Coffee Table', 'F:\\Home & kitchen\\Home\\Wooden Coffee Table.jpg', 4999.00, 50),
(189, 3, 8, 'Ergonomic Office Chair', 'F:\\Home & kitchen\\Home\\Ergonomic Office Chair.jpg', 6999.00, 50),
(190, 3, 8, 'Queen Size Bed with Storage', 'F:\\Home & kitchen\\Home\\Queen Size Bed with Storage.jpg', 15999.00, 50),
(191, 3, 8, 'Shoe Rack Organizer', 'F:\\Home & kitchen\\Home\\Shoe Rack Organizer.jpg', 3499.00, 50),
(192, 3, 8, 'Bookshelf with Cabinet', 'F:\\Home & kitchen\\Home\\Bookshelf with Cabinet.jpg', 5999.00, 50),
(193, 3, 9, 'Basmati Rice (5kg)', 'F:\\Home & kitchen\\Basic needs\\Basmati Rice.jpg', 599.00, 50),
(194, 3, 9, 'Chana Dal (1kg)', 'F:\\Home & kitchen\\Basic needs\\Chana Dal.jpg', 149.00, 50),
(195, 3, 9, 'Whole Wheat Flour (5kg)', 'F:\\Home & kitchen\\Basic needs\\Whole Wheat Flour.jpg', 299.00, 50),
(196, 3, 9, 'Moong Dal (1kg)', 'F:\\Home & kitchen\\Basic needs\\Moong Dal.jpg', 159.00, 50),
(197, 3, 9, 'Black Urad Dal (1kg)', 'F:\\Home & kitchen\\Basic needs\\Black Urad Dal.jpg', 179.00, 50),
(198, 3, 9, 'Turmeric Powder (200g)', 'F:\\Home & kitchen\\Basic needs\\Turmeric Powder.jpg', 99.00, 50),
(199, 3, 9, 'Red Chili Powder (200g)', 'F:\\Home & kitchen\\Basic needs\\Red Chili Powder.jpg', 129.00, 50),
(200, 3, 9, 'Coriander Powder (200g)', 'F:\\Home & kitchen\\Basic needs\\Coriander Powder.jpg', 119.00, 50),
(201, 3, 9, 'Garam Masala (100g)', 'F:\\Home & kitchen\\Basic needs\\Garam Masala.jpg', 149.00, 50),
(202, 3, 9, 'Cumin Seeds (100g)', 'F:\\Home & kitchen\\Basic needs\\Cumin Seeds.jpg', 139.00, 50),
(203, 3, 9, 'Aloo Bhujia (400g)', 'F:\\Home & kitchen\\Basic needs\\Aloo Bhujia.jpg', 110.00, 50),
(204, 3, 9, 'Salted Peanuts (250g)', 'F:\\Home & kitchen\\Basic needs\\Salted Peanuts.jpg', 90.00, 50),
(205, 3, 9, 'Khatta Meetha Mixture (500g)', 'F:\\Home & kitchen\\Basic needs\\Khatta Meetha Mixture.jpg', 120.00, 50),
(206, 3, 9, 'Banana Chips (250g)', 'F:\\Home & kitchen\\Basic needs\\Banana Chips.jpg', 150.00, 50),
(207, 3, 9, 'Green Tea (100 Bags)', 'F:\\Home & kitchen\\Basic needs\\Green Tea.jpeg', 250.00, 50),
(208, 3, 9, 'Instant Coffee Powder (200g)', 'F:\\Home & kitchen\\Basic needs\\Instant Coffee Powder.jpeg', 350.00, 50),
(209, 3, 9, 'Lemon Flavored Herbal Tea (50g)', 'F:\\Home & kitchen\\Basic needs\\Lemon Flavored Herbal Tea.jpg', 175.00, 50),
(210, 3, 9, 'Mango Juice (1L)', 'F:\\Home & kitchen\\Basic needs\\Mango Juice.jpg', 80.00, 50),
(211, 3, 9, 'Coconut Water (500ml)', 'F:\\Home & kitchen\\Basic needs\\Coconut Water.jpeg', 70.00, 50),
(212, 3, 9, 'Almonds (500g)', 'F:\\Home & kitchen\\Basic needs\\Almonds.jpg', 550.00, 50),
(213, 3, 9, 'Cashews (500g)', 'F:\\Home & kitchen\\Basic needs\\Cashews.jpg', 650.00, 50),
(214, 3, 9, 'Walnuts (250g)', 'F:\\Home & kitchen\\Basic needs\\Walnuts.jpg', 700.00, 50),
(215, 3, 9, 'Pistachios (250g)', 'F:\\Home & kitchen\\Basic needs\\Pistachios.jpg', 750.00, 50),
(216, 3, 9, 'Raisins (500g)', 'F:\\Home & kitchen\\Basic needs\\Raisins.jpg', 325.00, 50),
(217, 3, 9, 'Full Cream Milk (1L)', 'F:\\Home & kitchen\\Basic needs\\Full Cream Milk.jpg', 70.00, 50),
(218, 3, 9, 'Paneer (500g)', 'F:\\Home & kitchen\\Basic needs\\Paneer.jpg', 225.00, 50),
(219, 3, 9, 'Greek Yogurt (400g)', 'F:\\Home & kitchen\\Basic needs\\Greek Yogurt.jpg', 175.00, 50),
(220, 3, 9, 'Salted Butter (500g)', 'F:\\Home & kitchen\\Basic needs\\Salted Butter.jpeg', 250.00, 50),
(221, 3, 9, 'Cheddar Cheese (200g)', 'F:\\Home & kitchen\\Basic needs\\Cheddar Cheese.jpg', 275.00, 50),
(334, 1, NULL, 'testing', NULL, 1.00, 50);

-- --------------------------------------------------------

--
-- Table structure for table `subcategories`
--

CREATE TABLE `subcategories` (
  `scid` int(11) NOT NULL,
  `cid` int(11) DEFAULT NULL,
  `name` varchar(255) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `subcategories`
--

INSERT INTO `subcategories` (`scid`, `cid`, `name`) VALUES
(1, 1, 'Men\'s Wear'),
(2, 1, 'Women\'s Wear'),
(3, 2, 'Mobiles'),
(4, 2, 'Laptops'),
(5, 3, 'Furniture'),
(6, 3, 'Appliances'),
(7, 3, 'Home Decor'),
(8, 3, 'Furniture'),
(9, 3, 'Basic Needs');

-- --------------------------------------------------------

--
-- Table structure for table `user`
--

CREATE TABLE `user` (
  `user_id` int(11) NOT NULL,
  `username` varchar(50) NOT NULL,
  `email` varchar(100) NOT NULL,
  `password` varchar(255) NOT NULL,
  `verified` tinyint(1) DEFAULT 0,
  `role` enum('user','admin') DEFAULT 'user',
  `balance` decimal(10,2) DEFAULT 5000.00
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `user`
--

INSERT INTO `user` (`user_id`, `username`, `email`, `password`, `verified`, `role`, `balance`) VALUES
(4, 'admin', 'admin@dkmart.com', 'admin123', 1, 'admin', 4300.00),
(13, 'divit1', 'divit.sbmp@gmail.com', '123', 1, 'user', 3250.00),
(14, 'Divit', 'divitparekh@gmail.com', '123', 1, 'user', 1600.00);

--
-- Indexes for dumped tables
--

--
-- Indexes for table `cart`
--
ALTER TABLE `cart`
  ADD PRIMARY KEY (`id`),
  ADD KEY `product_id` (`product_id`);

--
-- Indexes for table `categories`
--
ALTER TABLE `categories`
  ADD PRIMARY KEY (`cid`);

--
-- Indexes for table `logged_in_user`
--
ALTER TABLE `logged_in_user`
  ADD PRIMARY KEY (`user_id`);

--
-- Indexes for table `payments`
--
ALTER TABLE `payments`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `products`
--
ALTER TABLE `products`
  ADD PRIMARY KEY (`pid`),
  ADD KEY `cid` (`cid`),
  ADD KEY `scid` (`scid`);

--
-- Indexes for table `subcategories`
--
ALTER TABLE `subcategories`
  ADD PRIMARY KEY (`scid`),
  ADD KEY `cid` (`cid`);

--
-- Indexes for table `user`
--
ALTER TABLE `user`
  ADD PRIMARY KEY (`user_id`),
  ADD UNIQUE KEY `email` (`email`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `cart`
--
ALTER TABLE `cart`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=69;

--
-- AUTO_INCREMENT for table `categories`
--
ALTER TABLE `categories`
  MODIFY `cid` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT for table `payments`
--
ALTER TABLE `payments`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=27;

--
-- AUTO_INCREMENT for table `products`
--
ALTER TABLE `products`
  MODIFY `pid` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=335;

--
-- AUTO_INCREMENT for table `subcategories`
--
ALTER TABLE `subcategories`
  MODIFY `scid` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=10;

--
-- AUTO_INCREMENT for table `user`
--
ALTER TABLE `user`
  MODIFY `user_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=15;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `cart`
--
ALTER TABLE `cart`
  ADD CONSTRAINT `cart_ibfk_1` FOREIGN KEY (`product_id`) REFERENCES `products` (`pid`) ON DELETE CASCADE;

--
-- Constraints for table `logged_in_user`
--
ALTER TABLE `logged_in_user`
  ADD CONSTRAINT `logged_in_user_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `user` (`user_id`);

--
-- Constraints for table `products`
--
ALTER TABLE `products`
  ADD CONSTRAINT `products_ibfk_1` FOREIGN KEY (`cid`) REFERENCES `categories` (`cid`) ON DELETE CASCADE,
  ADD CONSTRAINT `products_ibfk_2` FOREIGN KEY (`scid`) REFERENCES `subcategories` (`scid`) ON DELETE CASCADE;

--
-- Constraints for table `subcategories`
--
ALTER TABLE `subcategories`
  ADD CONSTRAINT `subcategories_ibfk_1` FOREIGN KEY (`cid`) REFERENCES `categories` (`cid`) ON DELETE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
