CREATE DATABASE MarketIntelligenceDB;
GO

USE MarketIntelligenceDB;
GO

CREATE TABLE CompetitorLaptopPrices (
    LaptopID INT IDENTITY(1,1) PRIMARY KEY,
    Title NVARCHAR(255),
    Brand NVARCHAR(50),
    Price DECIMAL(10, 2),
    Description NVARCHAR(MAX),
    ReviewCount INT,
    Scraped_At DATETIME
);
GO