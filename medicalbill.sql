-- phpMyAdmin SQL Dump
-- version 3.3.9
-- http://www.phpmyadmin.net
--
-- Host: localhost
-- Generation Time: May 16, 2022 at 07:44 AM
-- Server version: 5.5.8
-- PHP Version: 5.3.5

SET SQL_MODE="NO_AUTO_VALUE_ON_ZERO";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8 */;

--
-- Database: `medicalbill`
--

-- --------------------------------------------------------

--
-- Table structure for table `booking`
--

CREATE TABLE IF NOT EXISTS `booking` (
  `bookid` int(11) NOT NULL AUTO_INCREMENT,
  `uid` varchar(11) NOT NULL,
  `cid` varchar(50) NOT NULL,
  `status` varchar(50) NOT NULL,
  `date` varchar(110) NOT NULL,
  PRIMARY KEY (`bookid`)
) ENGINE=InnoDB  DEFAULT CHARSET=latin1 AUTO_INCREMENT=8 ;

--
-- Dumping data for table `booking`
--

INSERT INTO `booking` (`bookid`, `uid`, `cid`, `status`, `date`) VALUES
(1, '1', '', 'paid', '10'),
(2, '1', '2', 'booked', '2022-03-30 20:07:33.106268'),
(3, '1', '4', 'booked', '2022-03-30 20:07:33.106268'),
(4, '1', '5', 'booked', '2022-03-30 20:07:33.106268'),
(6, '0', '7', 'booked', '2022-05-15 15:02:22.570875'),
(7, 'admin', '11', 'booked', '2022-05-16 11:04:59.440693');

-- --------------------------------------------------------

--
-- Table structure for table `cart`
--

CREATE TABLE IF NOT EXISTS `cart` (
  `cartid` int(11) NOT NULL AUTO_INCREMENT,
  `uid` varchar(11) NOT NULL,
  `quantityneeded` varchar(30) NOT NULL,
  `status` varchar(30) NOT NULL,
  `pid` int(11) NOT NULL,
  `date` varchar(100) NOT NULL,
  `total` varchar(100) NOT NULL,
  PRIMARY KEY (`cartid`)
) ENGINE=InnoDB  DEFAULT CHARSET=latin1 AUTO_INCREMENT=12 ;

--
-- Dumping data for table `cart`
--

INSERT INTO `cart` (`cartid`, `uid`, `quantityneeded`, `status`, `pid`, `date`, `total`) VALUES
(2, '1', '1', 'booked', 1, '2022-03-30 18:59:11.360028', ''),
(4, '1', '1', 'booked', 1, '2022-03-30 19:00:42.198586', ''),
(5, '1', '1', 'booked', 1, '2022-03-30 19:00:56.163795', ''),
(7, 'admin', '5', 'booked', 1, '2022-05-15 13:24:55.291501', ''),
(9, 'employee', '45', 'addedtocart', 2, '2022-05-16 10:16:09.802530', '450'),
(10, 'employee', '1', 'addedtocart', 2, '2022-05-16 10:16:13.830785', '10'),
(11, 'admin', '1', 'booked', 2, '2022-05-16 10:58:03.078873', '10');

-- --------------------------------------------------------

--
-- Table structure for table `category`
--

CREATE TABLE IF NOT EXISTS `category` (
  `cid` int(11) NOT NULL AUTO_INCREMENT,
  `category` varchar(100) NOT NULL,
  PRIMARY KEY (`cid`)
) ENGINE=InnoDB  DEFAULT CHARSET=latin1 AUTO_INCREMENT=4 ;

--
-- Dumping data for table `category`
--

INSERT INTO `category` (`cid`, `category`) VALUES
(1, 'Adjuvants, Immunologic (130)'),
(2, 'abc'),
(3, 'abc');

-- --------------------------------------------------------

--
-- Table structure for table `dealerbill`
--

CREATE TABLE IF NOT EXISTS `dealerbill` (
  `dbid` int(11) NOT NULL AUTO_INCREMENT,
  `did` varchar(100) NOT NULL,
  `image` varchar(100) NOT NULL,
  `status` varchar(100) NOT NULL,
  PRIMARY KEY (`dbid`)
) ENGINE=InnoDB  DEFAULT CHARSET=latin1 AUTO_INCREMENT=2 ;

--
-- Dumping data for table `dealerbill`
--

INSERT INTO `dealerbill` (`dbid`, `did`, `image`, `status`) VALUES
(1, '1', '/media/dp_hm_slider03.jpg', 'added');

-- --------------------------------------------------------

--
-- Table structure for table `dealerreg`
--

CREATE TABLE IF NOT EXISTS `dealerreg` (
  `did` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(20) NOT NULL,
  `email` varchar(20) NOT NULL,
  `address` varchar(20) NOT NULL,
  `phoneno` varchar(11) NOT NULL,
  `company` varchar(20) NOT NULL,
  `product` varchar(20) NOT NULL,
  `district` varchar(20) NOT NULL,
  PRIMARY KEY (`did`)
) ENGINE=InnoDB  DEFAULT CHARSET=latin1 AUTO_INCREMENT=3 ;

--
-- Dumping data for table `dealerreg`
--

INSERT INTO `dealerreg` (`did`, `name`, `email`, `address`, `phoneno`, `company`, `product`, `district`) VALUES
(1, 'aswin', 'aswin@gmail.com', 'aswins villa', '9978788988', 'ASWINS COMPANY', 'paracetamol', 'Ernakulam');

-- --------------------------------------------------------

--
-- Table structure for table `delivaryaddress`
--

CREATE TABLE IF NOT EXISTS `delivaryaddress` (
  `daid` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(100) NOT NULL,
  `address` varchar(100) NOT NULL,
  `pincode` varchar(100) NOT NULL,
  `post` varchar(100) NOT NULL,
  `landmark` varchar(100) NOT NULL,
  `phoneno` varchar(100) NOT NULL,
  `uid` int(11) NOT NULL,
  PRIMARY KEY (`daid`)
) ENGINE=InnoDB  DEFAULT CHARSET=latin1 AUTO_INCREMENT=2 ;

--
-- Dumping data for table `delivaryaddress`
--

INSERT INTO `delivaryaddress` (`daid`, `name`, `address`, `pincode`, `post`, `landmark`, `phoneno`, `uid`) VALUES
(1, '', '', '', '', '', '', 1);

-- --------------------------------------------------------

--
-- Table structure for table `delivaryapprove`
--

CREATE TABLE IF NOT EXISTS `delivaryapprove` (
  `daid` int(11) NOT NULL AUTO_INCREMENT,
  `bid` varchar(100) NOT NULL,
  `delivaryid` varchar(100) NOT NULL,
  `status` varchar(100) NOT NULL,
  PRIMARY KEY (`daid`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1 AUTO_INCREMENT=1 ;

--
-- Dumping data for table `delivaryapprove`
--


-- --------------------------------------------------------

--
-- Table structure for table `deliverboyreg`
--

CREATE TABLE IF NOT EXISTS `deliverboyreg` (
  `did` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(20) NOT NULL,
  `email` varchar(20) NOT NULL,
  `address` varchar(20) NOT NULL,
  `phoneno` varchar(11) NOT NULL,
  `district` varchar(20) NOT NULL,
  PRIMARY KEY (`did`)
) ENGINE=InnoDB  DEFAULT CHARSET=latin1 AUTO_INCREMENT=2 ;

--
-- Dumping data for table `deliverboyreg`
--

INSERT INTO `deliverboyreg` (`did`, `name`, `email`, `address`, `phoneno`, `district`) VALUES
(1, 'vishnu', 'vishnu@gmail.com', 'vishnu vilasam', '9988787767', 'Ernakulam');

-- --------------------------------------------------------

--
-- Table structure for table `demand`
--

CREATE TABLE IF NOT EXISTS `demand` (
  `did` int(11) NOT NULL AUTO_INCREMENT,
  `medicinename` varchar(200) NOT NULL,
  `customername` varchar(100) NOT NULL,
  `phonenumber` varchar(100) NOT NULL,
  `status` varchar(100) NOT NULL,
  `dealerid` varchar(45) NOT NULL,
  `quantityneeded` varchar(100) NOT NULL,
  PRIMARY KEY (`did`)
) ENGINE=InnoDB  DEFAULT CHARSET=latin1 AUTO_INCREMENT=2 ;

--
-- Dumping data for table `demand`
--

INSERT INTO `demand` (`did`, `medicinename`, `customername`, `phonenumber`, `status`, `dealerid`, `quantityneeded`) VALUES
(1, 'hello', 'abc', '9988787789', 'added', '', '');

-- --------------------------------------------------------

--
-- Table structure for table `employee`
--

CREATE TABLE IF NOT EXISTS `employee` (
  `eid` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(20) NOT NULL,
  `email` varchar(20) NOT NULL,
  `address` varchar(20) NOT NULL,
  `phoneno` varchar(11) NOT NULL,
  `experience` varchar(20) NOT NULL,
  `salary` varchar(20) NOT NULL,
  `password` varchar(20) NOT NULL,
  `district` varchar(20) NOT NULL,
  PRIMARY KEY (`eid`)
) ENGINE=InnoDB  DEFAULT CHARSET=latin1 AUTO_INCREMENT=2 ;

--
-- Dumping data for table `employee`
--

INSERT INTO `employee` (`eid`, `name`, `email`, `address`, `phoneno`, `experience`, `salary`, `password`, `district`) VALUES
(1, 'arjun', 'arjun@gmail.com', 'arjuns villa', '9988981223', '2 year', '350000', '', 'None');

-- --------------------------------------------------------

--
-- Table structure for table `feedback`
--

CREATE TABLE IF NOT EXISTS `feedback` (
  `fid` int(11) NOT NULL AUTO_INCREMENT,
  `feedback` varchar(200) NOT NULL,
  `uid` int(11) NOT NULL,
  `reply` varchar(200) NOT NULL,
  PRIMARY KEY (`fid`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1 AUTO_INCREMENT=1 ;

--
-- Dumping data for table `feedback`
--


-- --------------------------------------------------------

--
-- Table structure for table `forgotpasswordrequestfromdealer`
--

CREATE TABLE IF NOT EXISTS `forgotpasswordrequestfromdealer` (
  `fid` int(11) NOT NULL AUTO_INCREMENT,
  `eid` varchar(100) NOT NULL,
  `status` varchar(100) NOT NULL,
  `type` varchar(100) NOT NULL,
  PRIMARY KEY (`fid`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1 AUTO_INCREMENT=1 ;

--
-- Dumping data for table `forgotpasswordrequestfromdealer`
--


-- --------------------------------------------------------

--
-- Table structure for table `forgotrequest`
--

CREATE TABLE IF NOT EXISTS `forgotrequest` (
  `fid` int(11) NOT NULL AUTO_INCREMENT,
  `did` varchar(100) NOT NULL,
  `status` varchar(100) NOT NULL,
  `type` varchar(100) NOT NULL,
  PRIMARY KEY (`fid`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1 AUTO_INCREMENT=1 ;

--
-- Dumping data for table `forgotrequest`
--


-- --------------------------------------------------------

--
-- Table structure for table `login`
--

CREATE TABLE IF NOT EXISTS `login` (
  `username` varchar(50) NOT NULL,
  `password` varchar(50) NOT NULL,
  `usertype` varchar(50) NOT NULL,
  `status` varchar(70) NOT NULL,
  `loginid` int(11) NOT NULL AUTO_INCREMENT,
  `uname` varchar(100) NOT NULL,
  PRIMARY KEY (`loginid`)
) ENGINE=InnoDB  DEFAULT CHARSET=latin1 AUTO_INCREMENT=10 ;

--
-- Dumping data for table `login`
--

INSERT INTO `login` (`username`, `password`, `usertype`, `status`, `loginid`, `uname`) VALUES
('admin@gmail.com', 'admin', 'admin', 'approved', 1, ''),
('aswin@gmail.com', 'aswin', 'dealer', 'approved', 2, ''),
('udp@gmail.com', 'udp', 'dealer', 'approved', 3, ''),
('arjun@gmail.com', 'arjun', 'employee', 'approved', 4, ''),
('anu@gmail.com', 'anu', 'user', 'approved', 7, ''),
('aparna@gmail.com', 'aparna', 'user', 'approved', 8, ''),
('vishnu@gmail.com', 'vishnu', 'deliveryBoy', 'pending', 9, '');

-- --------------------------------------------------------

--
-- Table structure for table `outofstock`
--

CREATE TABLE IF NOT EXISTS `outofstock` (
  `oid` int(11) NOT NULL AUTO_INCREMENT,
  `productname` varchar(50) NOT NULL,
  `category` varchar(50) NOT NULL,
  `quantity` int(20) NOT NULL,
  `description` varchar(50) NOT NULL,
  `image` varchar(500) NOT NULL,
  `price` varchar(50) NOT NULL,
  `rack` int(11) NOT NULL,
  `expdate` varchar(100) NOT NULL,
  `status` varchar(100) NOT NULL,
  `dealerid` varchar(100) NOT NULL,
  `quantityneeded` varchar(100) NOT NULL,
  PRIMARY KEY (`oid`)
) ENGINE=InnoDB  DEFAULT CHARSET=latin1 AUTO_INCREMENT=6 ;

--
-- Dumping data for table `outofstock`
--

INSERT INTO `outofstock` (`oid`, `productname`, `category`, `quantity`, `description`, `image`, `price`, `rack`, `expdate`, `status`, `dealerid`, `quantityneeded`) VALUES
(1, '', '1', 0, '', '', '/media/1391796960_payment_method_card_visa_wKQKS5d', 0, '', '', '', ''),
(2, '', '1', 0, '', '', '/media/1391796960_payment_method_card_visa_wKQKS5d', 0, '', '', '', ''),
(3, 'paracetamol', 'None', 0, 'for fever', '', '/media/a3.jpg', 10, '', '', '', ''),
(4, 'paracetamol', 'None', 0, 'for fever', '', '/media/a3.jpg', 10, '', '', '', ''),
(5, 'paracetamol', 'None', 0, 'for fever', '', '/media/a3.jpg', 10, '', '', '', '');

-- --------------------------------------------------------

--
-- Table structure for table `prescription`
--

CREATE TABLE IF NOT EXISTS `prescription` (
  `pid` int(11) NOT NULL AUTO_INCREMENT,
  `hospitaldetails` varchar(100) NOT NULL,
  `doctordetails` varchar(100) NOT NULL,
  `description` varchar(100) NOT NULL,
  `status` varchar(100) NOT NULL,
  `image` varchar(100) NOT NULL,
  `user` varchar(100) NOT NULL,
  PRIMARY KEY (`pid`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1 AUTO_INCREMENT=1 ;

--
-- Dumping data for table `prescription`
--


-- --------------------------------------------------------

--
-- Table structure for table `product`
--

CREATE TABLE IF NOT EXISTS `product` (
  `pid` int(11) NOT NULL AUTO_INCREMENT,
  `productname` varchar(50) NOT NULL,
  `category` varchar(50) NOT NULL,
  `quantity` int(20) NOT NULL,
  `description` varchar(50) NOT NULL,
  `image` varchar(500) NOT NULL,
  `price` varchar(50) NOT NULL,
  `rack` int(11) NOT NULL,
  `expdate` varchar(100) NOT NULL,
  `status` varchar(100) NOT NULL,
  PRIMARY KEY (`pid`)
) ENGINE=InnoDB  DEFAULT CHARSET=latin1 AUTO_INCREMENT=3 ;

--
-- Dumping data for table `product`
--

INSERT INTO `product` (`pid`, `productname`, `category`, `quantity`, `description`, `image`, `price`, `rack`, `expdate`, `status`) VALUES
(1, 'paracetamol', 'None', 100, 'for fever', '/media/a3.jpg', '10', 1, '', ''),
(2, '', '1', 4455, '', '/media/1391796960_payment_method_card_visa_wKQKS5d.png', '10', 1, '', '');

-- --------------------------------------------------------

--
-- Table structure for table `rack`
--

CREATE TABLE IF NOT EXISTS `rack` (
  `rid` int(11) NOT NULL AUTO_INCREMENT,
  `rackno` varchar(100) NOT NULL,
  `rtype` varchar(100) NOT NULL,
  `position` varchar(100) NOT NULL,
  PRIMARY KEY (`rid`)
) ENGINE=InnoDB  DEFAULT CHARSET=latin1 AUTO_INCREMENT=3 ;

--
-- Dumping data for table `rack`
--

INSERT INTO `rack` (`rid`, `rackno`, `rtype`, `position`) VALUES
(1, '1', 'A', 'left '),
(2, '2', 'Vetinary', 'right corner');

-- --------------------------------------------------------

--
-- Table structure for table `staffattendence`
--

CREATE TABLE IF NOT EXISTS `staffattendence` (
  `sid` int(11) NOT NULL AUTO_INCREMENT,
  `eid` varchar(100) NOT NULL,
  `logintime` varchar(200) NOT NULL,
  `logouttime` varchar(200) NOT NULL,
  `date` varchar(100) NOT NULL,
  PRIMARY KEY (`sid`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1 AUTO_INCREMENT=1 ;

--
-- Dumping data for table `staffattendence`
--


-- --------------------------------------------------------

--
-- Table structure for table `userreg`
--

CREATE TABLE IF NOT EXISTS `userreg` (
  `uid` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(20) NOT NULL,
  `email` varchar(20) NOT NULL,
  `address` varchar(20) NOT NULL,
  `phoneno` varchar(11) NOT NULL,
  `district` varchar(20) NOT NULL,
  PRIMARY KEY (`uid`)
) ENGINE=InnoDB  DEFAULT CHARSET=latin1 AUTO_INCREMENT=3 ;

--
-- Dumping data for table `userreg`
--

INSERT INTO `userreg` (`uid`, `name`, `email`, `address`, `phoneno`, `district`) VALUES
(1, 'anu', 'anu@gmail.com', 'anus villa', '7878788898', 'Ernakulam'),
(2, 'aparna', 'aparna@gmail.com', 'aparanavilla', '9988898990', 'Ernakulam');
