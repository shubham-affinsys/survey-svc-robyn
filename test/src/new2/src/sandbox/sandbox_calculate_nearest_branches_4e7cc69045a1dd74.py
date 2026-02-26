def run():
    global slot_user_lat
    global slot_user_long
    global slot_nearest_atms
    global slot_user_lat
    global slot_user_long
    global slot_nearest_atms
    global slot_nearest_atms
    global slot_location
    global slot_location
    location_service_response = """
    <s:Envelope xmlns:s="http://schemas.xmlsoap.org/soap/envelope/">
       <s:Header>
          <ActivityId CorrelationId="7c7debc1-13a8-45b7-b6b5-3215983fad80" xmlns="http://schemas.microsoft.com/2004/09/ServiceModel/Diagnostics">98f19c20-7727-491f-972f-059c2f31cf55</ActivityId>
       </s:Header>
       <s:Body>
          <GetLocationsResponse xmlns="http://tempuri.org/">
             <GetLocationsResult xmlns:a="http://schemas.datacontract.org/2004/07/WCF_SOAP_REST_Service" xmlns:i="http://www.w3.org/2001/XMLSchema-instance">
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>785</a:LocationID>
                   <a:Title>Baniyas Cooperative Society</a:Title>
                   <a:Title_AR>جمعية بني ياس التعاونية</a:Title_AR>
                   <a:Address1>Al Ansari Exchange</a:Address1>
                   <a:Address1_AR>الأنصاري للصرافة</a:Address1_AR>
                   <a:Address2>Al Ansari Exchange</a:Address2>
                   <a:Address2_AR>الأنصاري للصرافة</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.55506</a:Latitude>
                   <a:Longitude>54.694013</a:Longitude>
                   <a:Landmark>Al Ansari Exchange</a:Landmark>
                   <a:Landmark_AR>الأنصاري للصرافة</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL SHAHAMA OLD</a:Area>
                   <a:AreaID>967</a:AreaID>
                   <a:Area_AR>الشهامة القديمة</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:47:59</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2018-09-27T16:17:56</a:updateTimeStamp>
                   <a:BranchID>66</a:BranchID>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>786</a:LocationID>
                   <a:Title>ADNOC Petroleum station</a:Title>
                   <a:Title_AR>محطة بترول أدنوك</a:Title_AR>
                   <a:Address1>Abdulla Bin Otaiba school</a:Address1>
                   <a:Address1_AR>مدرسة عبدالله بن عتيبة</a:Address1_AR>
                   <a:Address2>Abdulla Bin Otaiba school</a:Address2>
                   <a:Address2_AR>مدرسة عبدالله بن عتيبة</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.42978056</a:Latitude>
                   <a:Longitude>54.39408333</a:Longitude>
                   <a:Landmark>Abdulla Bin Otaiba school</a:Landmark>
                   <a:Landmark_AR>مدرسة عبدالله بن عتيبة</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Mushrif</a:Area>
                   <a:AreaID>978</a:AreaID>
                   <a:Area_AR>المشرف</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:47:59</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2018-09-27T16:17:55</a:updateTimeStamp>
                   <a:BranchID>44</a:BranchID>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>787</a:LocationID>
                   <a:Title>ADNOC Petroleum station</a:Title>
                   <a:Title_AR>محطة بترول أدنوك</a:Title_AR>
                   <a:Address1>Shahama - Silaa road</a:Address1>
                   <a:Address1_AR>طريق الشهامة - السلع</a:Address1_AR>
                   <a:Address2>Shahama - Silaa road</a:Address2>
                   <a:Address2_AR>طريق الشهامة - السلع</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.3554</a:Latitude>
                   <a:Longitude>54.64463611</a:Longitude>
                   <a:Landmark>Shahama - Silaa road</a:Landmark>
                   <a:Landmark_AR>طريق الشهامة - السلع</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>SHAKHBOUT CITY</a:Area>
                   <a:AreaID>989</a:AreaID>
                   <a:Area_AR>مدينة شخبوط</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:47:59</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2018-07-18T16:39:01</a:updateTimeStamp>
                   <a:BranchID>12345</a:BranchID>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>788</a:LocationID>
                   <a:Title>ADNOC Petroleum station</a:Title>
                   <a:Title_AR>محطة بترول أدنوك</a:Title_AR>
                   <a:Address1>Al Faya Truck road exit</a:Address1>
                   <a:Address1_AR>مخرج الفاية - طريق الشاحنات</a:Address1_AR>
                   <a:Address2>Al Faya Truck road exit</a:Address2>
                   <a:Address2_AR>مخرج الفاية - طريق الشاحنات</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.21781111</a:Latitude>
                   <a:Longitude>54.8523</a:Longitude>
                   <a:Landmark>Al Faya Truck road exit</a:Landmark>
                   <a:Landmark_AR>مخرج الفاية - طريق الشاحنات</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Khatim</a:Area>
                   <a:AreaID>1000</a:AreaID>
                   <a:Area_AR>الختم</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:00</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2018-09-27T16:17:56</a:updateTimeStamp>
                   <a:BranchID>6</a:BranchID>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>789</a:LocationID>
                   <a:Title>ADNOC Petroleum station</a:Title>
                   <a:Title_AR>محطة بترول أدنوك</a:Title_AR>
                   <a:Address1>Al Arab mall</a:Address1>
                   <a:Address1_AR>مول العرب</a:Address1_AR>
                   <a:Address2>Al Arab mall</a:Address2>
                   <a:Address2_AR>مول العرب</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.36408611</a:Latitude>
                   <a:Longitude>54.52300278</a:Longitude>
                   <a:Landmark>Al Arab mall</a:Landmark>
                   <a:Landmark_AR>مول العرب</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>MUSSAFAH  M-40</a:Area>
                   <a:AreaID>1008</a:AreaID>
                   <a:Area_AR>المصفح م -40</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:00</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2018-09-27T16:17:56</a:updateTimeStamp>
                   <a:BranchID>2</a:BranchID>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>790</a:LocationID>
                   <a:Title>ADNOC Petroleum station</a:Title>
                   <a:Title_AR>محطة بترول أدنوك</a:Title_AR>
                   <a:Address1>Al Sila Exit</a:Address1>
                   <a:Address1_AR>مخرج السلع</a:Address1_AR>
                   <a:Address2>Al Sila Exit</a:Address2>
                   <a:Address2_AR>مخرج السلع</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.322225</a:Latitude>
                   <a:Longitude>54.58823333</a:Longitude>
                   <a:Landmark>Al Sila Exit</a:Landmark>
                   <a:Landmark_AR>مخرج السلع</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Mohamed Bin Zayed City</a:Area>
                   <a:AreaID>1009</a:AreaID>
                   <a:Area_AR>مدينة محمد بن زايد</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:01</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2018-09-27T16:17:56</a:updateTimeStamp>
                   <a:BranchID>2</a:BranchID>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>791</a:LocationID>
                   <a:Title>ADNOC Petroleum station</a:Title>
                   <a:Title_AR>محطة بترول أدنوك</a:Title_AR>
                   <a:Address1>Al Samha Masjid</a:Address1>
                   <a:Address1_AR>مسجد السمحة</a:Address1_AR>
                   <a:Address2>Al Samha Masjid</a:Address2>
                   <a:Address2_AR>مسجد السمحة</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.67066667</a:Latitude>
                   <a:Longitude>54.75934722</a:Longitude>
                   <a:Landmark>Al Samha Masjid</a:Landmark>
                   <a:Landmark_AR>مسجد السمحة</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Samha</a:Area>
                   <a:AreaID>1010</a:AreaID>
                   <a:Area_AR>السمحه</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:01</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2018-09-27T16:17:55</a:updateTimeStamp>
                   <a:BranchID>2</a:BranchID>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>792</a:LocationID>
                   <a:Title>Bein Al Jasrain Cooperative Society</a:Title>
                   <a:Title_AR>جمعية بين الجسرين التعاونية</a:Title_AR>
                   <a:Address1>Sheikh Shakhboot Bin Sultan Masjid</a:Address1>
                   <a:Address1_AR>جامع الشيخ شخبوط بن سلطان</a:Address1_AR>
                   <a:Address2>Sheikh Shakhboot Bin Sultan Masjid</a:Address2>
                   <a:Address2_AR>جامع الشيخ شخبوط بن سلطان</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.40722222</a:Latitude>
                   <a:Longitude>54.50583333</a:Longitude>
                   <a:Landmark>Sheikh Shakhboot Bin Sultan Masjid</a:Landmark>
                   <a:Landmark_AR>جامع الشيخ شخبوط بن سلطان</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL MAQTA</a:Area>
                   <a:AreaID>1011</a:AreaID>
                   <a:Area_AR>المقطع</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:01</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2018-09-27T16:17:55</a:updateTimeStamp>
                   <a:BranchID>22</a:BranchID>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>793</a:LocationID>
                   <a:Title>Carrefour</a:Title>
                   <a:Title_AR>كارفور</a:Title_AR>
                   <a:Address1>Emirates Motor Company</a:Address1>
                   <a:Address1_AR>شركة الإمارات للسيارات</a:Address1_AR>
                   <a:Address2>Emirates Motor Company</a:Address2>
                   <a:Address2_AR>شركة الإمارات للسيارات</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.423056</a:Latitude>
                   <a:Longitude>54.451667</a:Longitude>
                   <a:Landmark>Emirates Motor Company</a:Landmark>
                   <a:Landmark_AR>شركة الإمارات للسيارات</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Zayed Sports City</a:Area>
                   <a:AreaID>1012</a:AreaID>
                   <a:Area_AR>مدينة زايد الرياضية</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:02</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2018-09-27T16:17:55</a:updateTimeStamp>
                   <a:BranchID>5</a:BranchID>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>794</a:LocationID>
                   <a:Title>Dhafra Cooperative Society</a:Title>
                   <a:Title_AR>جمعية الظفرة التعاونية</a:Title_AR>
                   <a:Address1>Al Ahalia Medical Center</a:Address1>
                   <a:Address1_AR>الأهلية ميديكال سنتر</a:Address1_AR>
                   <a:Address2>Al Ahalia Medical Center</a:Address2>
                   <a:Address2_AR>الأهلية ميديكال سنتر</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>23.844444</a:Latitude>
                   <a:Longitude>52.808056</a:Longitude>
                   <a:Landmark>Al Ahalia Medical Center</a:Landmark>
                   <a:Landmark_AR>الأهلية ميديكال سنتر</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Ghayathi</a:Area>
                   <a:AreaID>968</a:AreaID>
                   <a:Area_AR>غياثي</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:02</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2018-09-27T16:17:55</a:updateTimeStamp>
                   <a:BranchID>5</a:BranchID>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>795</a:LocationID>
                   <a:Title>Dhafra Cooperative Society</a:Title>
                   <a:Title_AR>جمعية الظفرة التعاونية</a:Title_AR>
                   <a:Address1>Al Noor medical clinics</a:Address1>
                   <a:Address1_AR>عيادات النور الطبية</a:Address1_AR>
                   <a:Address2>Al Noor medical clinics</a:Address2>
                   <a:Address2_AR>عيادات النور الطبية</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>23.651944</a:Latitude>
                   <a:Longitude>53.705833</a:Longitude>
                   <a:Landmark>Al Noor medical clinics</a:Landmark>
                   <a:Landmark_AR>عيادات النور الطبية</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Madinat Zayed Western region</a:Area>
                   <a:AreaID>969</a:AreaID>
                   <a:Area_AR>مدينة زايد المنطقة الغربية</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:03</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2018-09-27T16:17:46</a:updateTimeStamp>
                   <a:BranchID>7</a:BranchID>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>796</a:LocationID>
                   <a:Title>Emirates General Market Hamdan</a:Title>
                   <a:Title_AR>سوق الإمارات العام حمدان</a:Title_AR>
                   <a:Address1>Emax Electronics</a:Address1>
                   <a:Address1_AR>ايماكس للإلكترونيات</a:Address1_AR>
                   <a:Address2>Emax Electronics</a:Address2>
                   <a:Address2_AR>ايماكس للإلكترونيات</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.494375</a:Latitude>
                   <a:Longitude>54.37036389</a:Longitude>
                   <a:Landmark>Emax Electronics</a:Landmark>
                   <a:Landmark_AR>ايماكس للإلكترونيات</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Danah</a:Area>
                   <a:AreaID>970</a:AreaID>
                   <a:Area_AR>الدانه</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:03</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2018-09-27T16:17:46</a:updateTimeStamp>
                   <a:BranchID>345</a:BranchID>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>797</a:LocationID>
                   <a:Title>Emirates General Market</a:Title>
                   <a:Title_AR>سوق الإمارات العام</a:Title_AR>
                   <a:Address1>Sector 4</a:Address1>
                   <a:Address1_AR>القطاع 4</a:Address1_AR>
                   <a:Address2>Sector 4</a:Address2>
                   <a:Address2_AR>القطاع 4</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.3528</a:Latitude>
                   <a:Longitude>54.64857222</a:Longitude>
                   <a:Landmark>Sector 4</a:Landmark>
                   <a:Landmark_AR>القطاع 4</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Shawamekh</a:Area>
                   <a:AreaID>971</a:AreaID>
                   <a:Area_AR>الشوامخ</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:03</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2018-09-27T16:17:46</a:updateTimeStamp>
                   <a:BranchID>436</a:BranchID>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>798</a:LocationID>
                   <a:Title>K.M. Hypermarket</a:Title>
                   <a:Title_AR>ك.إم هايبرماركت</a:Title_AR>
                   <a:Address1>Al Bader Exchange</a:Address1>
                   <a:Address1_AR>البدر للصرافة</a:Address1_AR>
                   <a:Address2>Al Bader Exchange</a:Address2>
                   <a:Address2_AR>البدر للصرافة</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>23.659667</a:Latitude>
                   <a:Longitude>53.726472</a:Longitude>
                   <a:Landmark>Al Bader Exchange</a:Landmark>
                   <a:Landmark_AR>البدر للصرافة</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Madinat Zayed Western region</a:Area>
                   <a:AreaID>969</a:AreaID>
                   <a:Area_AR>مدينة زايد المنطقة الغربية</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:04</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2018-09-27T16:17:47</a:updateTimeStamp>
                   <a:BranchID>54624</a:BranchID>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>799</a:LocationID>
                   <a:Title>K.M. Trading</a:Title>
                   <a:Title_AR>ك.إم للتجارة</a:Title_AR>
                   <a:Address1>Al Ahalia Medical Center</a:Address1>
                   <a:Address1_AR>الأهلية ميديكال سنتر</a:Address1_AR>
                   <a:Address2>Al Ahalia Medical Center</a:Address2>
                   <a:Address2_AR>الأهلية ميديكال سنتر</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.34698</a:Latitude>
                   <a:Longitude>54.514864</a:Longitude>
                   <a:Landmark>Al Ahalia Medical Center</a:Landmark>
                   <a:Landmark_AR>الأهلية ميديكال سنتر</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>MUSSAFAH 32/1</a:Area>
                   <a:AreaID>972</a:AreaID>
                   <a:Area_AR>المصفح 32/1</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:04</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2018-09-27T16:17:46</a:updateTimeStamp>
                   <a:BranchID>26</a:BranchID>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>800</a:LocationID>
                   <a:Title>K.M. Trading</a:Title>
                   <a:Title_AR>ك.إم للتجارة</a:Title_AR>
                   <a:Address1>Masjid Bilal</a:Address1>
                   <a:Address1_AR>مسجد بلال</a:Address1_AR>
                   <a:Address2>Masjid Bilal</a:Address2>
                   <a:Address2_AR>مسجد بلال</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.491577</a:Latitude>
                   <a:Longitude>54.381141</a:Longitude>
                   <a:Landmark>Masjid Bilal</a:Landmark>
                   <a:Landmark_AR>مسجد بلال</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Zahiyah</a:Area>
                   <a:AreaID>973</a:AreaID>
                   <a:Area_AR>الزاهيه</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:04</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2018-09-27T16:17:45</a:updateTimeStamp>
                   <a:BranchID>256</a:BranchID>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>801</a:LocationID>
                   <a:Title>Khalidiyah Mall</a:Title>
                   <a:Title_AR>الخالدية مول</a:Title_AR>
                   <a:Address1>Shining Towers</a:Address1>
                   <a:Address1_AR>الأبراج الساطعه</a:Address1_AR>
                   <a:Address2>Shining Towers</a:Address2>
                   <a:Address2_AR>الأبراج الساطعه</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.470168</a:Latitude>
                   <a:Longitude>54.351799</a:Longitude>
                   <a:Landmark>Shining Towers</a:Landmark>
                   <a:Landmark_AR>الأبراج الساطعه</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL KHALIDIYAH</a:Area>
                   <a:AreaID>974</a:AreaID>
                   <a:Area_AR>الخالدية</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:04</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2018-09-27T16:17:45</a:updateTimeStamp>
                   <a:BranchID>76</a:BranchID>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>802</a:LocationID>
                   <a:Title>Lari Exchange</a:Title>
                   <a:Title_AR>لاري للصرافة</a:Title_AR>
                   <a:Address1>DU Service center</a:Address1>
                   <a:Address1_AR>مركز خدمة الاتصالات المتكاملة دو</a:Address1_AR>
                   <a:Address2>DU Service center</a:Address2>
                   <a:Address2_AR>مركز خدمة الاتصالات المتكاملة دو</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.488197</a:Latitude>
                   <a:Longitude>54.358715</a:Longitude>
                   <a:Landmark>DU Service center</a:Landmark>
                   <a:Landmark_AR>مركز خدمة الاتصالات المتكاملة دو</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Danah</a:Area>
                   <a:AreaID>970</a:AreaID>
                   <a:Area_AR>الدانه</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:05</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2018-09-27T16:17:45</a:updateTimeStamp>
                   <a:BranchID>767</a:BranchID>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>803</a:LocationID>
                   <a:Title>Lulu Express  Al Raha Mall</a:Title>
                   <a:Title_AR>لولو إكسبريس الراحة مول</a:Title_AR>
                   <a:Address1>Al Dar Head Quarter</a:Address1>
                   <a:Address1_AR>الدار العقارية - المكتب الرئيسي</a:Address1_AR>
                   <a:Address2>Al Dar Head Quarter</a:Address2>
                   <a:Address2_AR>الدار العقارية - المكتب الرئيسي</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.43893333</a:Latitude>
                   <a:Longitude>54.57433333</a:Longitude>
                   <a:Landmark>Al Dar Head Quarter</a:Landmark>
                   <a:Landmark_AR>الدار العقارية - المكتب الرئيسي</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Raha Beach</a:Area>
                   <a:AreaID>975</a:AreaID>
                   <a:Area_AR>شاطئ الراحه</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:05</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2018-09-27T16:17:46</a:updateTimeStamp>
                   <a:BranchID>536</a:BranchID>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>804</a:LocationID>
                   <a:Title>Mezyad Mall</a:Title>
                   <a:Title_AR>مزيد مول</a:Title_AR>
                   <a:Address1>Capital mall</a:Address1>
                   <a:Address1_AR>كابيتال مول</a:Address1_AR>
                   <a:Address2>Capital mall</a:Address2>
                   <a:Address2_AR>كابيتال مول</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.37337</a:Latitude>
                   <a:Longitude>54.538106</a:Longitude>
                   <a:Landmark>Capital mall</a:Landmark>
                   <a:Landmark_AR>كابيتال مول</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Mohamed Bin Zayed City</a:Area>
                   <a:AreaID>1009</a:AreaID>
                   <a:Area_AR>مدينة محمد بن زايد</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:05</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2018-09-27T16:17:45</a:updateTimeStamp>
                   <a:BranchID>456</a:BranchID>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>805</a:LocationID>
                   <a:Title>Marina Mall</a:Title>
                   <a:Title_AR>مارينا مول</a:Title_AR>
                   <a:Address1>Marina Mall</a:Address1>
                   <a:Address1_AR>مارينا مول</a:Address1_AR>
                   <a:Address2>Marina Mall</a:Address2>
                   <a:Address2_AR>مارينا مول</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.47561</a:Latitude>
                   <a:Longitude>54.322355</a:Longitude>
                   <a:Landmark>Marina Mall</a:Landmark>
                   <a:Landmark_AR>مارينا مول</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL MARINA</a:Area>
                   <a:AreaID>976</a:AreaID>
                   <a:Area_AR>المارينا</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:05</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2018-09-27T16:17:16</a:updateTimeStamp>
                   <a:BranchID>456</a:BranchID>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>806</a:LocationID>
                   <a:Title>Safeer Mall</a:Title>
                   <a:Title_AR>سفير مول</a:Title_AR>
                   <a:Address1>Cambridge High School</a:Address1>
                   <a:Address1_AR>مدرسة كامبريدج الثانوية</a:Address1_AR>
                   <a:Address2>Cambridge High School</a:Address2>
                   <a:Address2_AR>مدرسة كامبريدج الثانوية</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.34290278</a:Latitude>
                   <a:Longitude>54.53002778</a:Longitude>
                   <a:Landmark>Cambridge High School</a:Landmark>
                   <a:Landmark_AR>مدرسة كامبريدج الثانوية</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>MUSSAFAH COMMUNITY</a:Area>
                   <a:AreaID>977</a:AreaID>
                   <a:Area_AR>مصفح السكنية والتجارية</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:06</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2018-09-27T16:17:16</a:updateTimeStamp>
                   <a:BranchID>56</a:BranchID>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>807</a:LocationID>
                   <a:Title>UAE Exchange</a:Title>
                   <a:Title_AR>مركز الإمارات العربية المتحدة للصرافة</a:Title_AR>
                   <a:Address1>ICAD Residential City</a:Address1>
                   <a:Address1_AR>المصفح الصناعية م 40</a:Address1_AR>
                   <a:Address2>ICAD Residential City</a:Address2>
                   <a:Address2_AR>المصفح الصناعية م 40</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.3416</a:Latitude>
                   <a:Longitude>54.48777778</a:Longitude>
                   <a:Landmark>ICAD Residential City</a:Landmark>
                   <a:Landmark_AR>المصفح الصناعية م 40</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>ICAD Residential City</a:Area>
                   <a:AreaID>979</a:AreaID>
                   <a:Area_AR>مدينة إيكاد السكنية</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:06</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2018-09-27T16:17:17</a:updateTimeStamp>
                   <a:BranchID>256</a:BranchID>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>808</a:LocationID>
                   <a:Title>Al Wahda Mall</a:Title>
                   <a:Title_AR>الوحدة مول</a:Title_AR>
                   <a:Address1>Al Rawda Arjan hotel apartments</a:Address1>
                   <a:Address1_AR>الروضة أرجان للشقق الفندقية</a:Address1_AR>
                   <a:Address2>Al Rawda Arjan hotel apartments</a:Address2>
                   <a:Address2_AR>الروضة أرجان للشقق الفندقية</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.470278</a:Latitude>
                   <a:Longitude>54.372778</a:Longitude>
                   <a:Landmark>Al Rawda Arjan hotel apartments</a:Landmark>
                   <a:Landmark_AR>الروضة أرجان للشقق الفندقية</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Wahda</a:Area>
                   <a:AreaID>980</a:AreaID>
                   <a:Area_AR>الوحدة</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:06</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2018-09-27T16:17:16</a:updateTimeStamp>
                   <a:BranchID>2546</a:BranchID>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>809</a:LocationID>
                   <a:Title>Al Falah Plaza</a:Title>
                   <a:Title_AR>الفلاح بلازا</a:Title_AR>
                   <a:Address1>Costa cofee</a:Address1>
                   <a:Address1_AR>كوستا كوفي</a:Address1_AR>
                   <a:Address2>Costa cofee</a:Address2>
                   <a:Address2_AR>كوستا كوفي</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.47831667</a:Latitude>
                   <a:Longitude>54.37222222</a:Longitude>
                   <a:Landmark>Costa cofee</a:Landmark>
                   <a:Landmark_AR>كوستا كوفي</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Dhafra</a:Area>
                   <a:AreaID>981</a:AreaID>
                   <a:Area_AR>الظفرة</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:06</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2018-09-27T16:17:16</a:updateTimeStamp>
                   <a:BranchID>256</a:BranchID>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>810</a:LocationID>
                   <a:Title>Public Work Department old building</a:Title>
                   <a:Title_AR>مبنى دائرة الأشغال القديم</a:Title_AR>
                   <a:Address1>Shikh Sultan Bin Zayed Staduim</a:Address1>
                   <a:Address1_AR>ستاد الشيخ سلطان بن زايد</a:Address1_AR>
                   <a:Address2>Shikh Sultan Bin Zayed Staduim</a:Address2>
                   <a:Address2_AR>ستاد الشيخ سلطان بن زايد</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.46181389</a:Latitude>
                   <a:Longitude>54.37517222</a:Longitude>
                   <a:Landmark>Shikh Sultan Bin Zayed Staduim</a:Landmark>
                   <a:Landmark_AR>ستاد الشيخ سلطان بن زايد</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Karamah W14-02</a:Area>
                   <a:AreaID>982</a:AreaID>
                   <a:Area_AR>الكرامة غرب 14-02</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:07</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2018-09-27T16:17:15</a:updateTimeStamp>
                   <a:BranchID>45</a:BranchID>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>811</a:LocationID>
                   <a:Title>GEANT Supermarket</a:Title>
                   <a:Title_AR>جيانت سوبرماركت</a:Title_AR>
                   <a:Address1>Zayed University</a:Address1>
                   <a:Address1_AR>جامعة زايد</a:Address1_AR>
                   <a:Address2>Zayed University</a:Address2>
                   <a:Address2_AR>جامعة زايد</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.40045833</a:Latitude>
                   <a:Longitude>54.57543333</a:Longitude>
                   <a:Landmark>Zayed University</a:Landmark>
                   <a:Landmark_AR>جامعة زايد</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>KHALIFA CITY</a:Area>
                   <a:AreaID>983</a:AreaID>
                   <a:Area_AR>مدينة خليفة</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:07</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2018-09-27T16:17:15</a:updateTimeStamp>
                   <a:BranchID>34</a:BranchID>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>812</a:LocationID>
                   <a:Title>Al Raha Village Shopping Center</a:Title>
                   <a:Title_AR>مركز قرية الراحة للتسوق</a:Title_AR>
                   <a:Address1>Al Raha Village</a:Address1>
                   <a:Address1_AR>قرية الراحة</a:Address1_AR>
                   <a:Address2>Al Raha Village</a:Address2>
                   <a:Address2_AR>قرية الراحة</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.251975</a:Latitude>
                   <a:Longitude>54.62739722</a:Longitude>
                   <a:Landmark>Al Raha Village</a:Landmark>
                   <a:Landmark_AR>قرية الراحة</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL MAFRAQ WORKERS CITY</a:Area>
                   <a:AreaID>984</a:AreaID>
                   <a:Area_AR>مدينة المفرق للعمال</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:07</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2018-09-27T16:17:15</a:updateTimeStamp>
                   <a:BranchID>43</a:BranchID>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>813</a:LocationID>
                   <a:Title>Souk Makkah Center</a:Title>
                   <a:Title_AR>مركز سوق مكه</a:Title_AR>
                   <a:Address1>Pizza Hut</a:Address1>
                   <a:Address1_AR>بيتزا هت</a:Address1_AR>
                   <a:Address2>Pizza Hut</a:Address2>
                   <a:Address2_AR>بيتزا هت</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.29660278</a:Latitude>
                   <a:Longitude>54.63820556</a:Longitude>
                   <a:Landmark>Pizza Hut</a:Landmark>
                   <a:Landmark_AR>بيتزا هت</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>BANIYAS EAST</a:Area>
                   <a:AreaID>985</a:AreaID>
                   <a:Area_AR>بني ياس شرق</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:07</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2018-09-27T16:17:16</a:updateTimeStamp>
                   <a:BranchID>41</a:BranchID>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>814</a:LocationID>
                   <a:Title>Yas Mart trading</a:Title>
                   <a:Title_AR>ياس مارت للتجارة</a:Title_AR>
                   <a:Address1>East 13</a:Address1>
                   <a:Address1_AR>شرق 13</a:Address1_AR>
                   <a:Address2>East 13</a:Address2>
                   <a:Address2_AR>شرق 13</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.28661111</a:Latitude>
                   <a:Longitude>54.66369167</a:Longitude>
                   <a:Landmark>East 13</a:Landmark>
                   <a:Landmark_AR>شرق 13</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>BANIYAS EAST</a:Area>
                   <a:AreaID>985</a:AreaID>
                   <a:Area_AR>بني ياس شرق</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:08</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2018-09-27T16:17:14</a:updateTimeStamp>
                   <a:BranchID>534</a:BranchID>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>815</a:LocationID>
                   <a:Title>Hamed Center</a:Title>
                   <a:Title_AR>حامد سنتر</a:Title_AR>
                   <a:Address1>New Medical Center</a:Address1>
                   <a:Address1_AR>المركز الطبي الجديد</a:Address1_AR>
                   <a:Address2>New Medical Center</a:Address2>
                   <a:Address2_AR>المركز الطبي الجديد</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.485225</a:Latitude>
                   <a:Longitude>54.36276389</a:Longitude>
                   <a:Landmark>New Medical Center</a:Landmark>
                   <a:Landmark_AR>المركز الطبي الجديد</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Madinat Zayed</a:Area>
                   <a:AreaID>986</a:AreaID>
                   <a:Area_AR>مدينة زايد</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:08</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:49</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>816</a:LocationID>
                   <a:Title>UAE Exchange</a:Title>
                   <a:Title_AR>مركز الإمارات العربية المتحدة للصرافة</a:Title_AR>
                   <a:Address1>Starfor Hypermarket</a:Address1>
                   <a:Address1_AR>ستارفور هايبرماركت</a:Address1_AR>
                   <a:Address2>Starfor Hypermarket</a:Address2>
                   <a:Address2_AR>ستارفور هايبرماركت</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.37323611</a:Latitude>
                   <a:Longitude>54.49846944</a:Longitude>
                   <a:Landmark>Starfor Hypermarket</a:Landmark>
                   <a:Landmark_AR>ستارفور هايبرماركت</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>MUSSAFAH  M-14</a:Area>
                   <a:AreaID>987</a:AreaID>
                   <a:Area_AR>المصفح م -14</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:08</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:49</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>817</a:LocationID>
                   <a:Title>Hamdan Centre</a:Title>
                   <a:Title_AR>حمدان سنتر</a:Title_AR>
                   <a:Address1>Ajman University</a:Address1>
                   <a:Address1_AR>جامعة عجمان</a:Address1_AR>
                   <a:Address2>Ajman University</a:Address2>
                   <a:Address2_AR>جامعة عجمان</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.48895</a:Latitude>
                   <a:Longitude>54.36317222</a:Longitude>
                   <a:Landmark>Ajman University</a:Landmark>
                   <a:Landmark_AR>جامعة عجمان</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Danah</a:Area>
                   <a:AreaID>970</a:AreaID>
                   <a:Area_AR>الدانه</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:08</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:51</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>818</a:LocationID>
                   <a:Title>Al Madina Hypermarket</a:Title>
                   <a:Title_AR>هايبر ماركت المدينة</a:Title_AR>
                   <a:Address1>Al Jaber Camp</a:Address1>
                   <a:Address1_AR>مجمع الجابر السكني</a:Address1_AR>
                   <a:Address2>Al Jaber Camp</a:Address2>
                   <a:Address2_AR>مجمع الجابر السكني</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.284325</a:Latitude>
                   <a:Longitude>54.60680556</a:Longitude>
                   <a:Landmark>Al Jaber Camp</a:Landmark>
                   <a:Landmark_AR>مجمع الجابر السكني</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL MAFRAQ WORKERS CITY</a:Area>
                   <a:AreaID>984</a:AreaID>
                   <a:Area_AR>مدينة المفرق للعمال</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:09</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:46</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>819</a:LocationID>
                   <a:Title>Dhafra Cooperative Society</a:Title>
                   <a:Title_AR>جمعية الضفرة التعاونية</a:Title_AR>
                   <a:Address1>Liwa ADNOC Station</a:Address1>
                   <a:Address1_AR>محطة أدنوك للبترول</a:Address1_AR>
                   <a:Address2>Liwa ADNOC Station</a:Address2>
                   <a:Address2_AR>محطة أدنوك للبترول</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>23.14027778</a:Latitude>
                   <a:Longitude>53.79638889</a:Longitude>
                   <a:Landmark>Liwa ADNOC Station</a:Landmark>
                   <a:Landmark_AR>محطة أدنوك للبترول</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Liwa</a:Area>
                   <a:AreaID>988</a:AreaID>
                   <a:Area_AR>ليوا</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:09</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:45</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>820</a:LocationID>
                   <a:Title>Dhafra Cooperative Society</a:Title>
                   <a:Title_AR>جمعية الضفرة التعاونية المرفأ</a:Title_AR>
                   <a:Address1>TAMM Center</a:Address1>
                   <a:Address1_AR>مركز تمّ</a:Address1_AR>
                   <a:Address2>TAMM Center</a:Address2>
                   <a:Address2_AR>مركز تمّ</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.08833333</a:Latitude>
                   <a:Longitude>53.47888889</a:Longitude>
                   <a:Landmark>TAMM Center</a:Landmark>
                   <a:Landmark_AR>مركز تمّ</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>NEW AL MARFA</a:Area>
                   <a:AreaID>990</a:AreaID>
                   <a:Area_AR>المرفأ الجديدة</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:09</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:45</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>821</a:LocationID>
                   <a:Title>Dhafra Cooperative Society</a:Title>
                   <a:Title_AR>جمعية الضفرة التعاونية</a:Title_AR>
                   <a:Address1>Masjid Musab Bin Umair</a:Address1>
                   <a:Address1_AR>مسجد مصعب بن عمير</a:Address1_AR>
                   <a:Address2>Masjid Musab Bin Umair</a:Address2>
                   <a:Address2_AR>مسجد مصعب بن عمير</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.07382</a:Latitude>
                   <a:Longitude>51.760664</a:Longitude>
                   <a:Landmark>Masjid Musab Bin Umair</a:Landmark>
                   <a:Landmark_AR>مسجد مصعب بن عمير</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Sila'a</a:Area>
                   <a:AreaID>991</a:AreaID>
                   <a:Area_AR>السلع</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:09</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:46</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>822</a:LocationID>
                   <a:Title>Emirates General Market</a:Title>
                   <a:Title_AR>سوق الإمارات العام</a:Title_AR>
                   <a:Address1>Masjid Ruwais</a:Address1>
                   <a:Address1_AR>مسجد الرويس</a:Address1_AR>
                   <a:Address2>Masjid Ruwais</a:Address2>
                   <a:Address2_AR>مسجد الرويس</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.08702778</a:Latitude>
                   <a:Longitude>52.6535</a:Longitude>
                   <a:Landmark>Masjid Ruwais</a:Landmark>
                   <a:Landmark_AR>مسجد الرويس</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL RUWAIS CITY</a:Area>
                   <a:AreaID>992</a:AreaID>
                   <a:Area_AR>مدينة الرويس</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:10</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:43</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>823</a:LocationID>
                   <a:Title>Baniyas Spike Hyper Market</a:Title>
                   <a:Title_AR>هايبرماركت سنابل بني ياس</a:Title_AR>
                   <a:Address1>ICAD Residential City</a:Address1>
                   <a:Address1_AR>مدينة إيكاد السكنية</a:Address1_AR>
                   <a:Address2>ICAD Residential City</a:Address2>
                   <a:Address2_AR>مدينة إيكاد السكنية</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.34201944</a:Latitude>
                   <a:Longitude>54.49381389</a:Longitude>
                   <a:Landmark>ICAD Residential City</a:Landmark>
                   <a:Landmark_AR>مدينة إيكاد السكنية</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>ICAD I</a:Area>
                   <a:AreaID>993</a:AreaID>
                   <a:Area_AR>أبوظبي الصناعية 1</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:10</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:45</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>824</a:LocationID>
                   <a:Title>Choithram</a:Title>
                   <a:Title_AR>شويترام</a:Title_AR>
                   <a:Address1>Sheraton Khalidiya Suites</a:Address1>
                   <a:Address1_AR>شيراتون الخالدية للشقق الفندقية</a:Address1_AR>
                   <a:Address2>Sheraton Khalidiya Suites</a:Address2>
                   <a:Address2_AR>شيراتون الخالدية للشقق الفندقية</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.47376389</a:Latitude>
                   <a:Longitude>54.350175</a:Longitude>
                   <a:Landmark>Sheraton Khalidiya Suites</a:Landmark>
                   <a:Landmark_AR>شيراتون الخالدية للشقق الفندقية</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL MANHAL</a:Area>
                   <a:AreaID>994</a:AreaID>
                   <a:Area_AR>المنهل</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:10</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:44</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>825</a:LocationID>
                   <a:Title>Multi Hands Internet café</a:Title>
                   <a:Title_AR>ملتي هاندز أنترنت كافيه</a:Title_AR>
                   <a:Address1>Al Naser Village</a:Address1>
                   <a:Address1_AR>قرية النصر</a:Address1_AR>
                   <a:Address2>Al Naser Village</a:Address2>
                   <a:Address2_AR>قرية النصر</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.260566</a:Latitude>
                   <a:Longitude>54.630538</a:Longitude>
                   <a:Landmark>Al Naser Village</a:Landmark>
                   <a:Landmark_AR>قرية النصر</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL MAFRAQ WORKERS CITY</a:Area>
                   <a:AreaID>984</a:AreaID>
                   <a:Area_AR>مدينة المفرق للعمال</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:10</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:44</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>826</a:LocationID>
                   <a:Title>LuLu Express Fresh Market Electra</a:Title>
                   <a:Title_AR>لولو اكسبريس فريش ماركت إلكترا</a:Title_AR>
                   <a:Address1>Sands Hotel</a:Address1>
                   <a:Address1_AR>فندق ساندز</a:Address1_AR>
                   <a:Address2>Sands Hotel</a:Address2>
                   <a:Address2_AR>فندق ساندز</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.489329</a:Latitude>
                   <a:Longitude>54.368767</a:Longitude>
                   <a:Landmark>Sands Hotel</a:Landmark>
                   <a:Landmark_AR>فندق ساندز</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Danah</a:Area>
                   <a:AreaID>970</a:AreaID>
                   <a:Area_AR>الدانه</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:10</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:45</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>827</a:LocationID>
                   <a:Title>Lulu Center Salam street</a:Title>
                   <a:Title_AR>لولو سنتر شارع السلام</a:Title_AR>
                   <a:Address1>Southern Fried Chicken resturant</a:Address1>
                   <a:Address1_AR>مطعم الدجاج الجنوبي</a:Address1_AR>
                   <a:Address2>Southern Fried Chicken resturant</a:Address2>
                   <a:Address2_AR>مطعم الدجاج الجنوبي</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.498279</a:Latitude>
                   <a:Longitude>54.370597</a:Longitude>
                   <a:Landmark>Southern Fried Chicken resturant</a:Landmark>
                   <a:Landmark_AR>مطعم الدجاج الجنوبي</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Danah</a:Area>
                   <a:AreaID>970</a:AreaID>
                   <a:Area_AR>الدانه</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:11</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:39</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>828</a:LocationID>
                   <a:Title>Lulu Center Baniyas</a:Title>
                   <a:Title_AR>لولو سنتر بني ياس</a:Title_AR>
                   <a:Address1>Salama Bin Butti School</a:Address1>
                   <a:Address1_AR>مدرسة سلامة بن بطي</a:Address1_AR>
                   <a:Address2>Salama Bin Butti School</a:Address2>
                   <a:Address2_AR>مدرسة سلامة بن بطي</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.296448</a:Latitude>
                   <a:Longitude>54.636207</a:Longitude>
                   <a:Landmark>Salama Bin Butti School</a:Landmark>
                   <a:Landmark_AR>مدرسة سلامة بن بطي</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>BANIYAS EAST</a:Area>
                   <a:AreaID>985</a:AreaID>
                   <a:Area_AR>بني ياس شرق</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:11</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:39</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>829</a:LocationID>
                   <a:Title>Carrefour Al Seef</a:Title>
                   <a:Title_AR>كارفور</a:Title_AR>
                   <a:Address1>Al Seef Village</a:Address1>
                   <a:Address1_AR>قرية السيف</a:Address1_AR>
                   <a:Address2>Al Seef Village</a:Address2>
                   <a:Address2_AR>قرية السيف</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.435509</a:Latitude>
                   <a:Longitude>54.455734</a:Longitude>
                   <a:Landmark>Al Seef Village</a:Landmark>
                   <a:Landmark_AR>قرية السيف</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Muntazah</a:Area>
                   <a:AreaID>995</a:AreaID>
                   <a:Area_AR>المنتزه</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:11</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:40</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>830</a:LocationID>
                   <a:Title>Express Ghayathi</a:Title>
                   <a:Title_AR>إكسبرس غياثي</a:Title_AR>
                   <a:Address1>Ghayathi Industrial area</a:Address1>
                   <a:Address1_AR>المنطقة الصناعية في غياثي</a:Address1_AR>
                   <a:Address2>Ghayathi Industrial area</a:Address2>
                   <a:Address2_AR>المنطقة الصناعية في غياثي</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>23.915174</a:Latitude>
                   <a:Longitude>52.803751</a:Longitude>
                   <a:Landmark>Ghayathi Industrial area</a:Landmark>
                   <a:Landmark_AR>المنطقة الصناعية في غياثي</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Ghayathi</a:Area>
                   <a:AreaID>968</a:AreaID>
                   <a:Area_AR>غياثي</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:11</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:41</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>831</a:LocationID>
                   <a:Title>Alam Hypermarket M10</a:Title>
                   <a:Title_AR>هايبرماركت عالم</a:Title_AR>
                   <a:Address1>Royal Emirates Supermarket</a:Address1>
                   <a:Address1_AR>رويال الأمارات سوبرماركت</a:Address1_AR>
                   <a:Address2>Royal Emirates Supermarket</a:Address2>
                   <a:Address2_AR>رويال الأمارات سوبرماركت</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.37252</a:Latitude>
                   <a:Longitude>54.506673</a:Longitude>
                   <a:Landmark>Royal Emirates Supermarket</a:Landmark>
                   <a:Landmark_AR>رويال الأمارات سوبرماركت</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>MUSSAFAH  M-10</a:Area>
                   <a:AreaID>996</a:AreaID>
                   <a:Area_AR>المصفح م -10</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:12</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:38</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>832</a:LocationID>
                   <a:Title>Alam Hypermarket M24</a:Title>
                   <a:Title_AR>هايبرماركت عالم</a:Title_AR>
                   <a:Address1>Village mall</a:Address1>
                   <a:Address1_AR>القرية مول</a:Address1_AR>
                   <a:Address2>Village mall</a:Address2>
                   <a:Address2_AR>القرية مول</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.361375</a:Latitude>
                   <a:Longitude>54.517068</a:Longitude>
                   <a:Landmark>Village mall</a:Landmark>
                   <a:Landmark_AR>القرية مول</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>MUSSAFAH  M-24</a:Area>
                   <a:AreaID>997</a:AreaID>
                   <a:Area_AR>المصفح م -24</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:12</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:38</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>833</a:LocationID>
                   <a:Title>Pioneer Al Madina Ghayathi</a:Title>
                   <a:Title_AR>بايونيير المدينة غياثي</a:Title_AR>
                   <a:Address1>Ghayathi Industrial area</a:Address1>
                   <a:Address1_AR>المنطقة الصناعية في غياثي</a:Address1_AR>
                   <a:Address2>Ghayathi Industrial area</a:Address2>
                   <a:Address2_AR>المنطقة الصناعية في غياثي</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.03206</a:Latitude>
                   <a:Longitude>52.751165</a:Longitude>
                   <a:Landmark>Ghayathi Industrial area</a:Landmark>
                   <a:Landmark_AR>المنطقة الصناعية في غياثي</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Ghayathi</a:Area>
                   <a:AreaID>968</a:AreaID>
                   <a:Area_AR>غياثي</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:12</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:39</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>834</a:LocationID>
                   <a:Title>New Wafa Center</a:Title>
                   <a:Title_AR>مركز الوفاء الجديد</a:Title_AR>
                   <a:Address1>ICAD Residential City</a:Address1>
                   <a:Address1_AR>مدينة إيكاد السكنية</a:Address1_AR>
                   <a:Address2>ICAD Residential City</a:Address2>
                   <a:Address2_AR>مدينة إيكاد السكنية</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.345696</a:Latitude>
                   <a:Longitude>54.488299</a:Longitude>
                   <a:Landmark>ICAD Residential City</a:Landmark>
                   <a:Landmark_AR>مدينة إيكاد السكنية</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>MUSSAFAH  M-40</a:Area>
                   <a:AreaID>1008</a:AreaID>
                   <a:Area_AR>المصفح م -40</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:12</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:40</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>835</a:LocationID>
                   <a:Title>Yas Mall</a:Title>
                   <a:Title_AR>ياس مول</a:Title_AR>
                   <a:Address1>Ferrari World</a:Address1>
                   <a:Address1_AR>فراري وورلد</a:Address1_AR>
                   <a:Address2>Ferrari World</a:Address2>
                   <a:Address2_AR>فراري وورلد</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.489191</a:Latitude>
                   <a:Longitude>54.608981</a:Longitude>
                   <a:Landmark>Ferrari World</a:Landmark>
                   <a:Landmark_AR>فراري وورلد</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>YAS WEST</a:Area>
                   <a:AreaID>998</a:AreaID>
                   <a:Area_AR>ياس غرب</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:13</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:35</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>836</a:LocationID>
                   <a:Title>Al Madina Hyper Market  Raha Village</a:Title>
                   <a:Title_AR>هايبرماركت المدينة قرية الراحة</a:Title_AR>
                   <a:Address1>Al Raha Village</a:Address1>
                   <a:Address1_AR>قرية الراحة</a:Address1_AR>
                   <a:Address2>Al Raha Village</a:Address2>
                   <a:Address2_AR>قرية الراحة</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.251975</a:Latitude>
                   <a:Longitude>54.62739722</a:Longitude>
                   <a:Landmark>Al Raha Village</a:Landmark>
                   <a:Landmark_AR>قرية الراحة</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL MAFRAQ WORKERS CITY</a:Area>
                   <a:AreaID>984</a:AreaID>
                   <a:Area_AR>مدينة المفرق للعمال</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:13</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:34</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>837</a:LocationID>
                   <a:Title>Lulu Y Tower</a:Title>
                   <a:Title_AR>اللولو برج Y</a:Title_AR>
                   <a:Address1>Al Mamoora Atrium</a:Address1>
                   <a:Address1_AR>برج المعمورة</a:Address1_AR>
                   <a:Address2>Al Mamoora Atrium</a:Address2>
                   <a:Address2_AR>برج المعمورة</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.465211</a:Latitude>
                   <a:Longitude>54.386238</a:Longitude>
                   <a:Landmark>Al Mamoora Atrium</a:Landmark>
                   <a:Landmark_AR>برج المعمورة</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Nahyan area</a:Area>
                   <a:AreaID>999</a:AreaID>
                   <a:Area_AR>آل نهيان</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:13</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:38</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>838</a:LocationID>
                   <a:Title>Al Madina Supermarket  Rayan</a:Title>
                   <a:Title_AR>سوبرماركت المدينة الريان</a:Title_AR>
                   <a:Address1>Rayan Camp</a:Address1>
                   <a:Address1_AR>ريان كامب</a:Address1_AR>
                   <a:Address2>Rayan Camp</a:Address2>
                   <a:Address2_AR>ريان كامب</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.255202</a:Latitude>
                   <a:Longitude>54.631698</a:Longitude>
                   <a:Landmark>Rayan Camp</a:Landmark>
                   <a:Landmark_AR>ريان كامب</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL MAFRAQ WORKERS CITY</a:Area>
                   <a:AreaID>984</a:AreaID>
                   <a:Area_AR>مدينة المفرق للعمال</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:13</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:39</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>839</a:LocationID>
                   <a:Title>Parco Hypermarket</a:Title>
                   <a:Title_AR>هايبرماركت باركو</a:Title_AR>
                   <a:Address1>Hameem workers city</a:Address1>
                   <a:Address1_AR>مدينة حميم العمالية</a:Address1_AR>
                   <a:Address2>Hameem workers city</a:Address2>
                   <a:Address2_AR>مدينة حميم العمالية</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.151348</a:Latitude>
                   <a:Longitude>54.427353</a:Longitude>
                   <a:Landmark>Hameem workers city</a:Landmark>
                   <a:Landmark_AR>مدينة حميم العمالية</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Hameem workers city</a:Area>
                   <a:AreaID>1001</a:AreaID>
                   <a:Area_AR>مدينة حميم العمالية</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:14</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:33</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>840</a:LocationID>
                   <a:Title>UAE Exchange</a:Title>
                   <a:Title_AR>مركز الإمارات العربية المتحدة للصرافة</a:Title_AR>
                   <a:Address1>Mega Bazar supermarket</a:Address1>
                   <a:Address1_AR>سوبرماركت ميغا بازار</a:Address1_AR>
                   <a:Address2>Mega Bazar supermarket</a:Address2>
                   <a:Address2_AR>سوبرماركت ميغا بازار</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.029472</a:Latitude>
                   <a:Longitude>52.754026</a:Longitude>
                   <a:Landmark>Mega Bazar supermarket</a:Landmark>
                   <a:Landmark_AR>سوبرماركت ميغا بازار</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Ghayathi</a:Area>
                   <a:AreaID>968</a:AreaID>
                   <a:Area_AR>غياثي</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:14</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:33</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>841</a:LocationID>
                   <a:Title>Al Rayana Complex</a:Title>
                   <a:Title_AR>مجمع الريانة السكني</a:Title_AR>
                   <a:Address1>Coleman apartments</a:Address1>
                   <a:Address1_AR>كولمان للشقق الفندقية</a:Address1_AR>
                   <a:Address2>Coleman apartments</a:Address2>
                   <a:Address2_AR>كولمان للشقق الفندقية</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.4117942</a:Latitude>
                   <a:Longitude>54.5361409</a:Longitude>
                   <a:Landmark>Coleman apartments</a:Landmark>
                   <a:Landmark_AR>كولمان للشقق الفندقية</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL RAYYANA</a:Area>
                   <a:AreaID>1002</a:AreaID>
                   <a:Area_AR>الريانة</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:48:14</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:34</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>842</a:LocationID>
                   <a:Title>UAE Exchange</a:Title>
                   <a:Title_AR>مركز الإمارات العربية المتحدة للصرافة</a:Title_AR>
                   <a:Address1>K M Hypermarket</a:Address1>
                   <a:Address1_AR>ك إم هايبرماركت</a:Address1_AR>
                   <a:Address2>K M Hypermarket</a:Address2>
                   <a:Address2_AR>ك إم هايبرماركت</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.346784</a:Latitude>
                   <a:Longitude>54.515985</a:Longitude>
                   <a:Landmark>K M Hypermarket</a:Landmark>
                   <a:Landmark_AR>ك إم هايبرماركت</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Masafi-Fujairah</a:Area>
                   <a:AreaID>1135</a:AreaID>
                   <a:Area_AR>مسافي - الفجيرة</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:49:38</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:33</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>843</a:LocationID>
                   <a:Title>Abu Dhabi Branch</a:Title>
                   <a:Title_AR>فرع أبو ظبي الرئيسي</a:Title_AR>
                   <a:Address1>ETISALAT Head office Building 2</a:Address1>
                   <a:Address1_AR>مبنى اتصالات الرئيسي 2</a:Address1_AR>
                   <a:Address2>ETISALAT Head office Building 2</a:Address2>
                   <a:Address2_AR>مبنى اتصالات الرئيسي 2</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.481944</a:Latitude>
                   <a:Longitude>54.360278</a:Longitude>
                   <a:Landmark>ETISALAT Head office Building 2</a:Landmark>
                   <a:Landmark_AR>مبنى اتصالات الرئيسي 2</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>Madinat Zayed</a:Area>
                   <a:AreaID>986</a:AreaID>
                   <a:Area_AR>مدينة زايد</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:49:38</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2018-11-26T15:55:13</a:updateTimeStamp>
                   <a:BranchID>003</a:BranchID>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>844</a:LocationID>
                   <a:Title>Al Salam Branch</a:Title>
                   <a:Title_AR>فرع السلام</a:Title_AR>
                   <a:Address1>KIA Motors</a:Address1>
                   <a:Address1_AR>كيا موتورز</a:Address1_AR>
                   <a:Address2>KIA Motors</a:Address2>
                   <a:Address2_AR>كيا موتورز</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.49251667</a:Latitude>
                   <a:Longitude>54.37727778</a:Longitude>
                   <a:Landmark>KIA Motors</a:Landmark>
                   <a:Landmark_AR>كيا موتورز</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>Al Zahiyah</a:Area>
                   <a:AreaID>973</a:AreaID>
                   <a:Area_AR>الزاهيه</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:49:39</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2018-05-26T14:52:00</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>845</a:LocationID>
                   <a:Title>Abu Dhabi Corniche Branch</a:Title>
                   <a:Title_AR>فرع الكورنيش</a:Title_AR>
                   <a:Address1>Abu Dhabi Company for Onshore Oil Operations</a:Address1>
                   <a:Address1_AR>شركة أبو ظبي للعمليات البترولية البرية</a:Address1_AR>
                   <a:Address2>Abu Dhabi Company for Onshore Oil Operations</a:Address2>
                   <a:Address2_AR>شركة أبو ظبي للعمليات البترولية البرية</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.47226667</a:Latitude>
                   <a:Longitude>54.34139722</a:Longitude>
                   <a:Landmark>Abu Dhabi Company for Onshore Oil Operations</a:Landmark>
                   <a:Landmark_AR>شركة أبو ظبي للعمليات البترولية البرية</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>Al Khubeirah</a:Area>
                   <a:AreaID>1003</a:AreaID>
                   <a:Area_AR>الخبيرة</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:49:39</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:33</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>846</a:LocationID>
                   <a:Title>Al Wahda Mall Branch</a:Title>
                   <a:Title_AR>فرع الوحدة مول</a:Title_AR>
                   <a:Address1>Abu Dhabi Bus Station</a:Address1>
                   <a:Address1_AR>محطة الباصات في أبوظبي</a:Address1_AR>
                   <a:Address2>Abu Dhabi Bus Station</a:Address2>
                   <a:Address2_AR>محطة الباصات في أبوظبي</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.470687</a:Latitude>
                   <a:Longitude>54.372482</a:Longitude>
                   <a:Landmark>Abu Dhabi Bus Station</a:Landmark>
                   <a:Landmark_AR>محطة الباصات في أبوظبي</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 10AM – 10PM</a:Timings>
                   <a:Area>Al Wahda</a:Area>
                   <a:AreaID>980</a:AreaID>
                   <a:Area_AR>الوحدة</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 10 صباحاً الى 10 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:49:39</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:32</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>847</a:LocationID>
                   <a:Title>Baniyas Branch</a:Title>
                   <a:Title_AR>فرع بني ياس</a:Title_AR>
                   <a:Address1>External roads police stations</a:Address1>
                   <a:Address1_AR>مركز دوريات الطرق الخارجية</a:Address1_AR>
                   <a:Address2>External roads police stations</a:Address2>
                   <a:Address2_AR>مركز دوريات الطرق الخارجية</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.30932222</a:Latitude>
                   <a:Longitude>54.60734444</a:Longitude>
                   <a:Landmark>External roads police stations</a:Landmark>
                   <a:Landmark_AR>مركز دوريات الطرق الخارجية</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>BANIYAS EAST</a:Area>
                   <a:AreaID>985</a:AreaID>
                   <a:Area_AR>بني ياس شرق</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:49:39</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>6</a:ServiceID>
                         <a:Title>Johara</a:Title>
                         <a:Title_AR>جوهرة</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:32</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>848</a:LocationID>
                   <a:Title>Khalidya Ladies Branch</a:Title>
                   <a:Title_AR>فرع الخالدية فرع للسيدات</a:Title_AR>
                   <a:Address1>ADNOC car service center</a:Address1>
                   <a:Address1_AR>مركز أدنوك لخدمة السيارات</a:Address1_AR>
                   <a:Address2>ADNOC car service center</a:Address2>
                   <a:Address2_AR>مركز أدنوك لخدمة السيارات</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.471788</a:Latitude>
                   <a:Longitude>54.345375</a:Longitude>
                   <a:Landmark>ADNOC car service center</a:Landmark>
                   <a:Landmark_AR>مركز أدنوك لخدمة السيارات</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>AL KHALIDIYAH</a:Area>
                   <a:AreaID>974</a:AreaID>
                   <a:Area_AR>الخالدية</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:49:40</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:29</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>849</a:LocationID>
                   <a:Title>Musaffah Branch</a:Title>
                   <a:Title_AR>فرع المصفح</a:Title_AR>
                   <a:Address1>ADNOC Station</a:Address1>
                   <a:Address1_AR>محطة أدنوك</a:Address1_AR>
                   <a:Address2>ADNOC Station</a:Address2>
                   <a:Address2_AR>محطة أدنوك</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.372778</a:Latitude>
                   <a:Longitude>54.517778</a:Longitude>
                   <a:Landmark>ADNOC Station</a:Landmark>
                   <a:Landmark_AR>محطة أدنوك</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>MUSSAFAH  M-3</a:Area>
                   <a:AreaID>1004</a:AreaID>
                   <a:Area_AR>المصفح م -3</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:49:40</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:28</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>850</a:LocationID>
                   <a:Title>Al Muroor Branch</a:Title>
                   <a:Title_AR>فرع المرور</a:Title_AR>
                   <a:Address1>Al Worood Private School</a:Address1>
                   <a:Address1_AR>مدرسة الورود الخاصة</a:Address1_AR>
                   <a:Address2>Al Worood Private School</a:Address2>
                   <a:Address2_AR>مدرسة الورود الخاصة</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.432515</a:Latitude>
                   <a:Longitude>54.436332</a:Longitude>
                   <a:Landmark>Al Worood Private School</a:Landmark>
                   <a:Landmark_AR>مدرسة الورود الخاصة</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>Al Aman</a:Area>
                   <a:AreaID>1005</a:AreaID>
                   <a:Area_AR>الأمان</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:49:41</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:27</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>851</a:LocationID>
                   <a:Title>Madinat Zayed Branch</a:Title>
                   <a:Title_AR>فرع مدينة زايد</a:Title_AR>
                   <a:Address1>Al Noor Medical Clinics</a:Address1>
                   <a:Address1_AR>عيادات النور الطبية</a:Address1_AR>
                   <a:Address2>Al Noor Medical Clinics</a:Address2>
                   <a:Address2_AR>عيادات النور الطبية</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>23.668523</a:Latitude>
                   <a:Longitude>53.697541</a:Longitude>
                   <a:Landmark>Al Noor Medical Clinics</a:Landmark>
                   <a:Landmark_AR>عيادات النور الطبية</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>Madinat Zayed Western region</a:Area>
                   <a:AreaID>969</a:AreaID>
                   <a:Area_AR>مدينة زايد المنطقة الغربية</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:49:41</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:28</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>852</a:LocationID>
                   <a:Title>Khalifa Park Branch</a:Title>
                   <a:Title_AR>فرع منتزه خليفة</a:Title_AR>
                   <a:Address1>Ministry of Labor</a:Address1>
                   <a:Address1_AR>وزارة العمل</a:Address1_AR>
                   <a:Address2>Ministry of Labor</a:Address2>
                   <a:Address2_AR>وزارة العمل</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.43216</a:Latitude>
                   <a:Longitude>54.464665</a:Longitude>
                   <a:Landmark>Ministry of Labor</a:Landmark>
                   <a:Landmark_AR>وزارة العمل</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>Al Muntazah</a:Area>
                   <a:AreaID>995</a:AreaID>
                   <a:Area_AR>المنتزه</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:49:42</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:28</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>853</a:LocationID>
                   <a:Title>Deerfields Mall Branch</a:Title>
                   <a:Title_AR>فرع ديرفيلدز مول</a:Title_AR>
                   <a:Address1>United Printing &amp; Publishing</a:Address1>
                   <a:Address1_AR>المتحدة للطباعة والنشر</a:Address1_AR>
                   <a:Address2>United Printing &amp; Publishing</a:Address2>
                   <a:Address2_AR>المتحدة للطباعة والنشر</a:Address2_AR>
                   <a:EmiratesID>1</a:EmiratesID>
                   <a:Emirates>Abu Dhabi</a:Emirates>
                   <a:Emirates_AR>أبو ظبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.523559</a:Latitude>
                   <a:Longitude>54.671382</a:Longitude>
                   <a:Landmark>United Printing &amp; Publishing</a:Landmark>
                   <a:Landmark_AR>المتحدة للطباعة والنشر</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 10AM – 10PM</a:Timings>
                   <a:Area>Old Al Bahya</a:Area>
                   <a:AreaID>1006</a:AreaID>
                   <a:Area_AR>الباهية القديمة</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 10 صباحاً الى 10 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:49:42</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:27</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>854</a:LocationID>
                   <a:Title>Al Ain City Centre</a:Title>
                   <a:Title_AR>العين سيتي سنتر</a:Title_AR>
                   <a:Address1>City seasons Hotel</a:Address1>
                   <a:Address1_AR>فندق سيتي سيزنز</a:Address1_AR>
                   <a:Address2>City seasons Hotel</a:Address2>
                   <a:Address2_AR>فندق سيتي سيزنز</a:Address2_AR>
                   <a:EmiratesID>3</a:EmiratesID>
                   <a:Emirates>Al Ain</a:Emirates>
                   <a:Emirates_AR>العين</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.22351</a:Latitude>
                   <a:Longitude>55.726973</a:Longitude>
                   <a:Landmark>City seasons Hotel</a:Landmark>
                   <a:Landmark_AR>فندق سيتي سيزنز</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>SHAREAT AL MUWAIJI</a:Area>
                   <a:AreaID>1026</a:AreaID>
                   <a:Area_AR>شريعة المويجعي</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:52:21</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:27</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>855</a:LocationID>
                   <a:Title>Al Ain Cooperative Society</a:Title>
                   <a:Title_AR>جمعية العين التعاونية</a:Title_AR>
                   <a:Address1>Masjid Al khalidiya</a:Address1>
                   <a:Address1_AR>مسجد الخالدية</a:Address1_AR>
                   <a:Address2>Masjid Al khalidiya</a:Address2>
                   <a:Address2_AR>مسجد الخالدية</a:Address2_AR>
                   <a:EmiratesID>3</a:EmiratesID>
                   <a:Emirates>Al Ain</a:Emirates>
                   <a:Emirates_AR>العين</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.16504444</a:Latitude>
                   <a:Longitude>55.67456389</a:Longitude>
                   <a:Landmark>Masjid Al khalidiya</a:Landmark>
                   <a:Landmark_AR>مسجد الخالدية</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Zakher</a:Area>
                   <a:AreaID>1027</a:AreaID>
                   <a:Area_AR>زاخر</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:52:22</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:22</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>856</a:LocationID>
                   <a:Title>Al Ain Cooperative Society</a:Title>
                   <a:Title_AR>جمعية العين التعاونية</a:Title_AR>
                   <a:Address1>Near Oasis international school</a:Address1>
                   <a:Address1_AR>بجانب مدرسة الواحة العالمية</a:Address1_AR>
                   <a:Address2>Near Oasis international school</a:Address2>
                   <a:Address2_AR>بجانب مدرسة الواحة العالمية</a:Address2_AR>
                   <a:EmiratesID>3</a:EmiratesID>
                   <a:Emirates>Al Ain</a:Emirates>
                   <a:Emirates_AR>العين</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.03988611</a:Latitude>
                   <a:Longitude>55.84451667</a:Longitude>
                   <a:Landmark>Near Oasis international school</a:Landmark>
                   <a:Landmark_AR>بجانب مدرسة الواحة العالمية</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Mazyad</a:Area>
                   <a:AreaID>1028</a:AreaID>
                   <a:Area_AR>مزيد</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:52:22</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:23</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>857</a:LocationID>
                   <a:Title>Al Ain Cooperative Society</a:Title>
                   <a:Title_AR>جمعية العين التعاونية</a:Title_AR>
                   <a:Address1>Al Yahar north park</a:Address1>
                   <a:Address1_AR>حديقة اليحر الشمالي</a:Address1_AR>
                   <a:Address2>Al Yahar north park</a:Address2>
                   <a:Address2_AR>حديقة اليحر الشمالي</a:Address2_AR>
                   <a:EmiratesID>3</a:EmiratesID>
                   <a:Emirates>Al Ain</a:Emirates>
                   <a:Emirates_AR>العين</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.220491</a:Latitude>
                   <a:Longitude>55.541697</a:Longitude>
                   <a:Landmark>Al Yahar north park</a:Landmark>
                   <a:Landmark_AR>حديقة اليحر الشمالي</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Yahar</a:Area>
                   <a:AreaID>1029</a:AreaID>
                   <a:Area_AR>اليحر</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:52:22</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:26</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>858</a:LocationID>
                   <a:Title>Al Ain Cooperative Society</a:Title>
                   <a:Title_AR>جمعية العين التعاونية</a:Title_AR>
                   <a:Address1>Al Muwaiji clinic</a:Address1>
                   <a:Address1_AR>عيادة المويجعي</a:Address1_AR>
                   <a:Address2>Al Muwaiji clinic</a:Address2>
                   <a:Address2_AR>عيادة المويجعي</a:Address2_AR>
                   <a:EmiratesID>3</a:EmiratesID>
                   <a:Emirates>Al Ain</a:Emirates>
                   <a:Emirates_AR>العين</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.207251</a:Latitude>
                   <a:Longitude>55.719883</a:Longitude>
                   <a:Landmark>Al Muwaiji clinic</a:Landmark>
                   <a:Landmark_AR>عيادة المويجعي</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Muwaiji</a:Area>
                   <a:AreaID>1030</a:AreaID>
                   <a:Area_AR>المويجعي</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:52:22</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:26</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>859</a:LocationID>
                   <a:Title>Al Ain Cooperative Society</a:Title>
                   <a:Title_AR>جمعية العين التعاونية</a:Title_AR>
                   <a:Address1>Masjid Al Ain</a:Address1>
                   <a:Address1_AR>مسجد العين</a:Address1_AR>
                   <a:Address2>Masjid Al Ain</a:Address2>
                   <a:Address2_AR>مسجد العين</a:Address2_AR>
                   <a:EmiratesID>3</a:EmiratesID>
                   <a:Emirates>Al Ain</a:Emirates>
                   <a:Emirates_AR>العين</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.151421</a:Latitude>
                   <a:Longitude>55.697117</a:Longitude>
                   <a:Landmark>Masjid Al Ain</a:Landmark>
                   <a:Landmark_AR>مسجد العين</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Zakher</a:Area>
                   <a:AreaID>1027</a:AreaID>
                   <a:Area_AR>زاخر</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:52:23</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:22</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>860</a:LocationID>
                   <a:Title>Al Ain Cooperative Society</a:Title>
                   <a:Title_AR>جمعية العين التعاونية</a:Title_AR>
                   <a:Address1>Al Khleef KG</a:Address1>
                   <a:Address1_AR>حضانة الخليف</a:Address1_AR>
                   <a:Address2>Al Khleef KG</a:Address2>
                   <a:Address2_AR>حضانة الخليف</a:Address2_AR>
                   <a:EmiratesID>3</a:EmiratesID>
                   <a:Emirates>Al Ain</a:Emirates>
                   <a:Emirates_AR>العين</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.313577</a:Latitude>
                   <a:Longitude>55.803451</a:Longitude>
                   <a:Landmark>Al Khleef KG</a:Landmark>
                   <a:Landmark_AR>حضانة الخليف</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Hili Khulaif</a:Area>
                   <a:AreaID>1031</a:AreaID>
                   <a:Area_AR>هيلي خليف</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:52:23</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:22</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>861</a:LocationID>
                   <a:Title>Al Ain Cooperative Society</a:Title>
                   <a:Title_AR>جمعية العين التعاونية</a:Title_AR>
                   <a:Address1>Red Crescent</a:Address1>
                   <a:Address1_AR>الهلال الأحمر</a:Address1_AR>
                   <a:Address2>Red Crescent</a:Address2>
                   <a:Address2_AR>الهلال الأحمر</a:Address2_AR>
                   <a:EmiratesID>3</a:EmiratesID>
                   <a:Emirates>Al Ain</a:Emirates>
                   <a:Emirates_AR>العين</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.22267</a:Latitude>
                   <a:Longitude>55.691858</a:Longitude>
                   <a:Landmark>Red Crescent</a:Landmark>
                   <a:Landmark_AR>الهلال الأحمر</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Khabisi - Al Ain</a:Area>
                   <a:AreaID>1032</a:AreaID>
                   <a:Area_AR>الخبيصي - العين</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:54:43</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:21</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>862</a:LocationID>
                   <a:Title>Al Ain Cooperative Society</a:Title>
                   <a:Title_AR>جمعية العين التعاونية</a:Title_AR>
                   <a:Address1>Souq area</a:Address1>
                   <a:Address1_AR>منطقة السوق</a:Address1_AR>
                   <a:Address2>Souq area</a:Address2>
                   <a:Address2_AR>منطقة السوق</a:Address2_AR>
                   <a:EmiratesID>3</a:EmiratesID>
                   <a:Emirates>Al Ain</a:Emirates>
                   <a:Emirates_AR>العين</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.220278</a:Latitude>
                   <a:Longitude>55.77</a:Longitude>
                   <a:Landmark>Souq area</a:Landmark>
                   <a:Landmark_AR>منطقة السوق</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Mutawaa</a:Area>
                   <a:AreaID>1033</a:AreaID>
                   <a:Area_AR>المطاوعة</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:54:43</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:22</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>863</a:LocationID>
                   <a:Title>Al Ain Cooperative Society</a:Title>
                   <a:Title_AR>جمعية العين التعاونية</a:Title_AR>
                   <a:Address1>Al Wagan Park</a:Address1>
                   <a:Address1_AR>حديقة الوجن</a:Address1_AR>
                   <a:Address2>Al Wagan Park</a:Address2>
                   <a:Address2_AR>حديقة الوجن</a:Address2_AR>
                   <a:EmiratesID>3</a:EmiratesID>
                   <a:Emirates>Al Ain</a:Emirates>
                   <a:Emirates_AR>العين</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>23.639408</a:Latitude>
                   <a:Longitude>55.564935</a:Longitude>
                   <a:Landmark>Al Wagan Park</a:Landmark>
                   <a:Landmark_AR>حديقة الوجن</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Wagan</a:Area>
                   <a:AreaID>1034</a:AreaID>
                   <a:Area_AR>الوجن</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:54:43</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:21</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>864</a:LocationID>
                   <a:Title>Al Ain Cooperative Society</a:Title>
                   <a:Title_AR>جمعية العين التعاونية</a:Title_AR>
                   <a:Address1>Al Salamat Family Park</a:Address1>
                   <a:Address1_AR>حديقة السلامات العائلية</a:Address1_AR>
                   <a:Address2>Al Salamat Family Park</a:Address2>
                   <a:Address2_AR>حديقة السلامات العائلية</a:Address2_AR>
                   <a:EmiratesID>3</a:EmiratesID>
                   <a:Emirates>Al Ain</a:Emirates>
                   <a:Emirates_AR>العين</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.203725</a:Latitude>
                   <a:Longitude>55.584753</a:Longitude>
                   <a:Landmark>Al Salamat Family Park</a:Landmark>
                   <a:Landmark_AR>حديقة السلامات العائلية</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Salamat</a:Area>
                   <a:AreaID>1035</a:AreaID>
                   <a:Area_AR>السلامات</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:54:43</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:21</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>865</a:LocationID>
                   <a:Title>Al Buteen Mall</a:Title>
                   <a:Title_AR>البطين مول</a:Title_AR>
                   <a:Address1>Greenland compound</a:Address1>
                   <a:Address1_AR>مجمع غرينلاند السكني</a:Address1_AR>
                   <a:Address2>Greenland compound</a:Address2>
                   <a:Address2_AR>مجمع غرينلاند السكني</a:Address2_AR>
                   <a:EmiratesID>3</a:EmiratesID>
                   <a:Emirates>Al Ain</a:Emirates>
                   <a:Emirates_AR>العين</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.210688</a:Latitude>
                   <a:Longitude>55.661922</a:Longitude>
                   <a:Landmark>Greenland compound</a:Landmark>
                   <a:Landmark_AR>مجمع غرينلاند السكني</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL BATEEN</a:Area>
                   <a:AreaID>1036</a:AreaID>
                   <a:Area_AR>البطين</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:54:44</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:16</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>866</a:LocationID>
                   <a:Title>Al Ain Cooperative Society</a:Title>
                   <a:Title_AR>جمعية العين التعاونية</a:Title_AR>
                   <a:Address1>Tawam Hospital</a:Address1>
                   <a:Address1_AR>مستشفى توام</a:Address1_AR>
                   <a:Address2>Tawam Hospital</a:Address2>
                   <a:Address2_AR>مستشفى توام</a:Address2_AR>
                   <a:EmiratesID>3</a:EmiratesID>
                   <a:Emirates>Al Ain</a:Emirates>
                   <a:Emirates_AR>العين</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.193056</a:Latitude>
                   <a:Longitude>55.646111</a:Longitude>
                   <a:Landmark>Tawam Hospital</a:Landmark>
                   <a:Landmark_AR>مستشفى توام</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Tawam</a:Area>
                   <a:AreaID>1037</a:AreaID>
                   <a:Area_AR>توام</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:54:44</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:20</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>867</a:LocationID>
                   <a:Title>Al Ain Cooperative Society</a:Title>
                   <a:Title_AR>جمعية العين التعاونية</a:Title_AR>
                   <a:Address1>Al Ain Women's college</a:Address1>
                   <a:Address1_AR>جامعة العين للبنات</a:Address1_AR>
                   <a:Address2>Al Ain Women's college</a:Address2>
                   <a:Address2_AR>جامعة العين للبنات</a:Address2_AR>
                   <a:EmiratesID>3</a:EmiratesID>
                   <a:Emirates>Al Ain</a:Emirates>
                   <a:Emirates_AR>العين</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.183286</a:Latitude>
                   <a:Longitude>55.726407</a:Longitude>
                   <a:Landmark>Al Ain Women's college</a:Landmark>
                   <a:Landmark_AR>جامعة العين للبنات</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Falaj Hazzaa</a:Area>
                   <a:AreaID>1038</a:AreaID>
                   <a:Area_AR>فلج هزاع</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:54:44</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:20</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>868</a:LocationID>
                   <a:Title>Al Falah Plaza</a:Title>
                   <a:Title_AR>الفلاح بلازا</a:Title_AR>
                   <a:Address1>Emirates commercial complex</a:Address1>
                   <a:Address1_AR>مجمع الإمارات التجاري</a:Address1_AR>
                   <a:Address2>Emirates commercial complex</a:Address2>
                   <a:Address2_AR>مجمع الإمارات التجاري</a:Address2_AR>
                   <a:EmiratesID>3</a:EmiratesID>
                   <a:Emirates>Al Ain</a:Emirates>
                   <a:Emirates_AR>العين</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.22439444</a:Latitude>
                   <a:Longitude>55.76213611</a:Longitude>
                   <a:Landmark>Emirates commercial complex</a:Landmark>
                   <a:Landmark_AR>مجمع الإمارات التجاري</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Mutawaa</a:Area>
                   <a:AreaID>1033</a:AreaID>
                   <a:Area_AR>المطاوعة</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:54:45</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:15</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>869</a:LocationID>
                   <a:Title>Al Safa Center</a:Title>
                   <a:Title_AR>مركز الصفا</a:Title_AR>
                   <a:Address1>Al Hili Civil Defence center</a:Address1>
                   <a:Address1_AR>مركز الدفاع المدني - الهيلي</a:Address1_AR>
                   <a:Address2>Al Hili Civil Defence center</a:Address2>
                   <a:Address2_AR>مركز الدفاع المدني - الهيلي</a:Address2_AR>
                   <a:EmiratesID>3</a:EmiratesID>
                   <a:Emirates>Al Ain</a:Emirates>
                   <a:Emirates_AR>العين</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.27687222</a:Latitude>
                   <a:Longitude>55.76353611</a:Longitude>
                   <a:Landmark>Al Hili Civil Defence center</a:Landmark>
                   <a:Landmark_AR>مركز الدفاع المدني - الهيلي</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Hili</a:Area>
                   <a:AreaID>1039</a:AreaID>
                   <a:Area_AR>الهيلي</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:54:46</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:14</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>870</a:LocationID>
                   <a:Title>Al Safa Center</a:Title>
                   <a:Title_AR>مركز الصفا</a:Title_AR>
                   <a:Address1>Al jimi Mall</a:Address1>
                   <a:Address1_AR>الجيمي مول</a:Address1_AR>
                   <a:Address2>Al jimi Mall</a:Address2>
                   <a:Address2_AR>الجيمي مول</a:Address2_AR>
                   <a:EmiratesID>3</a:EmiratesID>
                   <a:Emirates>Al Ain</a:Emirates>
                   <a:Emirates_AR>العين</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.24248333</a:Latitude>
                   <a:Longitude>55.73045278</a:Longitude>
                   <a:Landmark>Al jimi Mall</a:Landmark>
                   <a:Landmark_AR>الجيمي مول</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Jimi</a:Area>
                   <a:AreaID>1040</a:AreaID>
                   <a:Area_AR>الجيمي</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:54:45</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:16</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>871</a:LocationID>
                   <a:Title>Bawadi Mall</a:Title>
                   <a:Title_AR>بوادي مول</a:Title_AR>
                   <a:Address1>Livestock market</a:Address1>
                   <a:Address1_AR>سوق المواشي</a:Address1_AR>
                   <a:Address2>Livestock market</a:Address2>
                   <a:Address2_AR>سوق المواشي</a:Address2_AR>
                   <a:EmiratesID>3</a:EmiratesID>
                   <a:Emirates>Al Ain</a:Emirates>
                   <a:Emirates_AR>العين</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.159583</a:Latitude>
                   <a:Longitude>55.808806</a:Longitude>
                   <a:Landmark>Livestock market</a:Landmark>
                   <a:Landmark_AR>سوق المواشي</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Khrair</a:Area>
                   <a:AreaID>1041</a:AreaID>
                   <a:Area_AR>الخرير</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:54:45</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:16</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>872</a:LocationID>
                   <a:Title>Choithram Al Mada</a:Title>
                   <a:Title_AR>شويترام المدى</a:Title_AR>
                   <a:Address1>Al Noor Hospital</a:Address1>
                   <a:Address1_AR>مستشفى النور</a:Address1_AR>
                   <a:Address2>Al Noor Hospital</a:Address2>
                   <a:Address2_AR>مستشفى النور</a:Address2_AR>
                   <a:EmiratesID>3</a:EmiratesID>
                   <a:Emirates>Al Ain</a:Emirates>
                   <a:Emirates_AR>العين</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.223611</a:Latitude>
                   <a:Longitude>55.768056</a:Longitude>
                   <a:Landmark>Al Noor Hospital</a:Landmark>
                   <a:Landmark_AR>مستشفى النور</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Mutawaa</a:Area>
                   <a:AreaID>1033</a:AreaID>
                   <a:Area_AR>المطاوعة</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:54:46</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:15</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>873</a:LocationID>
                   <a:Title>Lulu Hypermarket</a:Title>
                   <a:Title_AR>لولو هايبرماركت</a:Title_AR>
                   <a:Address1>Boutiqe Mall</a:Address1>
                   <a:Address1_AR>بوتيك مول</a:Address1_AR>
                   <a:Address2>Boutiqe Mall</a:Address2>
                   <a:Address2_AR>بوتيك مول</a:Address2_AR>
                   <a:EmiratesID>3</a:EmiratesID>
                   <a:Emirates>Al Ain</a:Emirates>
                   <a:Emirates_AR>العين</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.20308889</a:Latitude>
                   <a:Longitude>55.76160556</a:Longitude>
                   <a:Landmark>Boutiqe Mall</a:Landmark>
                   <a:Landmark_AR>بوتيك مول</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL SANAIYA</a:Area>
                   <a:AreaID>1042</a:AreaID>
                   <a:Area_AR>الصناعية</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:54:46</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:16</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>874</a:LocationID>
                   <a:Title>Mega Mart Al Ain</a:Title>
                   <a:Title_AR>العين ميجا مارت</a:Title_AR>
                   <a:Address1>Al Jahely park</a:Address1>
                   <a:Address1_AR>حديقة الجاهلي</a:Address1_AR>
                   <a:Address2>Al Jahely park</a:Address2>
                   <a:Address2_AR>حديقة الجاهلي</a:Address2_AR>
                   <a:EmiratesID>3</a:EmiratesID>
                   <a:Emirates>Al Ain</a:Emirates>
                   <a:Emirates_AR>العين</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.2125</a:Latitude>
                   <a:Longitude>55.751944</a:Longitude>
                   <a:Landmark>Al Jahely park</a:Landmark>
                   <a:Landmark_AR>حديقة الجاهلي</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Mutawaa</a:Area>
                   <a:AreaID>1033</a:AreaID>
                   <a:Area_AR>المطاوعة</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:54:46</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:15</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>875</a:LocationID>
                   <a:Title>Safeer Mall Masoudi</a:Title>
                   <a:Title_AR>سفير مول</a:Title_AR>
                   <a:Address1>Asfar Resort</a:Address1>
                   <a:Address1_AR>منتجع أسفار</a:Address1_AR>
                   <a:Address2>Asfar Resort</a:Address2>
                   <a:Address2_AR>منتجع أسفار</a:Address2_AR>
                   <a:EmiratesID>3</a:EmiratesID>
                   <a:Emirates>Al Ain</a:Emirates>
                   <a:Emirates_AR>العين</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.27055556</a:Latitude>
                   <a:Longitude>55.74694444</a:Longitude>
                   <a:Landmark>Asfar Resort</a:Landmark>
                   <a:Landmark_AR>منتجع أسفار</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Masoudi</a:Area>
                   <a:AreaID>1043</a:AreaID>
                   <a:Area_AR>المسعودي</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:54:47</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:09</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>876</a:LocationID>
                   <a:Title>Lulu Hypermarket</a:Title>
                   <a:Title_AR>لولو هايبرماركت</a:Title_AR>
                   <a:Address1>Al Mudeef Park</a:Address1>
                   <a:Address1_AR>حديقة المضيف</a:Address1_AR>
                   <a:Address2>Al Mudeef Park</a:Address2>
                   <a:Address2_AR>حديقة المضيف</a:Address2_AR>
                   <a:EmiratesID>3</a:EmiratesID>
                   <a:Emirates>Al Ain</a:Emirates>
                   <a:Emirates_AR>العين</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.2327</a:Latitude>
                   <a:Longitude>55.77395833</a:Longitude>
                   <a:Landmark>Al Mudeef Park</a:Landmark>
                   <a:Landmark_AR>حديقة المضيف</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al kuwitat</a:Area>
                   <a:AreaID>1044</a:AreaID>
                   <a:Area_AR>الكويتات</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:54:47</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:15</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>877</a:LocationID>
                   <a:Title>Emirates Driving Company</a:Title>
                   <a:Title_AR>شركة الإمارات لتعليم قيادة السيارات</a:Title_AR>
                   <a:Address1>companies warehouses area</a:Address1>
                   <a:Address1_AR>منطقة مستودعات الشركات</a:Address1_AR>
                   <a:Address2>companies warehouses area</a:Address2>
                   <a:Address2_AR>منطقة مستودعات الشركات</a:Address2_AR>
                   <a:EmiratesID>3</a:EmiratesID>
                   <a:Emirates>Al Ain</a:Emirates>
                   <a:Emirates_AR>العين</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.14083333</a:Latitude>
                   <a:Longitude>55.83888889</a:Longitude>
                   <a:Landmark>companies warehouses area</a:Landmark>
                   <a:Landmark_AR>منطقة مستودعات الشركات</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Khrair</a:Area>
                   <a:AreaID>1041</a:AreaID>
                   <a:Area_AR>الخرير</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:54:47</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:14</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>878</a:LocationID>
                   <a:Title>Abu Hamad Trading</a:Title>
                   <a:Title_AR>أبو حمد للتجارة</a:Title_AR>
                   <a:Address1>Al Yaher Enterteinment Center</a:Address1>
                   <a:Address1_AR>مركز اليحر الترفيهي</a:Address1_AR>
                   <a:Address2>Al Yaher Enterteinment Center</a:Address2>
                   <a:Address2_AR>مركز اليحر الترفيهي</a:Address2_AR>
                   <a:EmiratesID>3</a:EmiratesID>
                   <a:Emirates>Al Ain</a:Emirates>
                   <a:Emirates_AR>العين</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.227074</a:Latitude>
                   <a:Longitude>55.563422</a:Longitude>
                   <a:Landmark>Al Yaher Enterteinment Center</a:Landmark>
                   <a:Landmark_AR>مركز اليحر الترفيهي</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Yahar</a:Area>
                   <a:AreaID>1029</a:AreaID>
                   <a:Area_AR>اليحر</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:54:48</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:08</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>879</a:LocationID>
                   <a:Title>Al Ain Cooperative Society</a:Title>
                   <a:Title_AR>جمعية العين التعاونية</a:Title_AR>
                   <a:Address1>Sweihan Boys school</a:Address1>
                   <a:Address1_AR>مدرسة سويحان للبنين</a:Address1_AR>
                   <a:Address2>Sweihan Boys school</a:Address2>
                   <a:Address2_AR>مدرسة سويحان للبنين</a:Address2_AR>
                   <a:EmiratesID>3</a:EmiratesID>
                   <a:Emirates>Al Ain</a:Emirates>
                   <a:Emirates_AR>العين</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.464668</a:Latitude>
                   <a:Longitude>55.331291</a:Longitude>
                   <a:Landmark>Sweihan Boys school</a:Landmark>
                   <a:Landmark_AR>مدرسة سويحان للبنين</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Sweihan</a:Area>
                   <a:AreaID>1045</a:AreaID>
                   <a:Area_AR>سويحان</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:54:48</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:09</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>880</a:LocationID>
                   <a:Title>Al Mustaqbal Supermarket</a:Title>
                   <a:Title_AR>سوبرماركت المستقبل</a:Title_AR>
                   <a:Address1>Al Ain Hospital</a:Address1>
                   <a:Address1_AR>مستشفى العين</a:Address1_AR>
                   <a:Address2>Al Ain Hospital</a:Address2>
                   <a:Address2_AR>مستشفى العين</a:Address2_AR>
                   <a:EmiratesID>3</a:EmiratesID>
                   <a:Emirates>Al Ain</a:Emirates>
                   <a:Emirates_AR>العين</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.227914</a:Latitude>
                   <a:Longitude>55.737367</a:Longitude>
                   <a:Landmark>Al Ain Hospital</a:Landmark>
                   <a:Landmark_AR>مستشفى العين</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Jimi</a:Area>
                   <a:AreaID>1040</a:AreaID>
                   <a:Area_AR>الجيمي</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:54:48</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:10</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>881</a:LocationID>
                   <a:Title>Al Ain Cooperative Society</a:Title>
                   <a:Title_AR>جمعية العين التعاونية</a:Title_AR>
                   <a:Address1>Al Ain Pharmacy</a:Address1>
                   <a:Address1_AR>صيدلية العين</a:Address1_AR>
                   <a:Address2>Al Ain Pharmacy</a:Address2>
                   <a:Address2_AR>صيدلية العين</a:Address2_AR>
                   <a:EmiratesID>3</a:EmiratesID>
                   <a:Emirates>Al Ain</a:Emirates>
                   <a:Emirates_AR>العين</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.094383</a:Latitude>
                   <a:Longitude>55.918294</a:Longitude>
                   <a:Landmark>Al Ain Pharmacy</a:Landmark>
                   <a:Landmark_AR>صيدلية العين</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Um Ghafa</a:Area>
                   <a:AreaID>1046</a:AreaID>
                   <a:Area_AR>أم غافه</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:54:49</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:07</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>882</a:LocationID>
                   <a:Title>Al Waha Mall</a:Title>
                   <a:Title_AR>الواحة مول</a:Title_AR>
                   <a:Address1>Hili Border Check post</a:Address1>
                   <a:Address1_AR>منفذ الهيلي الحدودي</a:Address1_AR>
                   <a:Address2>Hili Border Check post</a:Address2>
                   <a:Address2_AR>منفذ الهيلي الحدودي</a:Address2_AR>
                   <a:EmiratesID>3</a:EmiratesID>
                   <a:Emirates>Al Ain</a:Emirates>
                   <a:Emirates_AR>العين</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.263507</a:Latitude>
                   <a:Longitude>55.766024</a:Longitude>
                   <a:Landmark>Hili Border Check post</a:Landmark>
                   <a:Landmark_AR>منفذ الهيلي الحدودي</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Hili</a:Area>
                   <a:AreaID>1039</a:AreaID>
                   <a:Area_AR>الهيلي</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:54:49</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:07</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>883</a:LocationID>
                   <a:Title>Al Ain Branch</a:Title>
                   <a:Title_AR>فرع العين</a:Title_AR>
                   <a:Address1>Global round about</a:Address1>
                   <a:Address1_AR>دوّار العالم</a:Address1_AR>
                   <a:Address2>Global round about</a:Address2>
                   <a:Address2_AR>دوّار العالم</a:Address2_AR>
                   <a:EmiratesID>3</a:EmiratesID>
                   <a:Emirates>Al Ain</a:Emirates>
                   <a:Emirates_AR>العين</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.227778</a:Latitude>
                   <a:Longitude>55.765</a:Longitude>
                   <a:Landmark>Global round about</a:Landmark>
                   <a:Landmark_AR>دوّار العالم</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>Al Mutawaa</a:Area>
                   <a:AreaID>1033</a:AreaID>
                   <a:Area_AR>المطاوعة</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:54:49</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:09</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>884</a:LocationID>
                   <a:Title>Al Ain Mall Branch</a:Title>
                   <a:Title_AR>فرع العين مول</a:Title_AR>
                   <a:Address1>Al Ain Mall</a:Address1>
                   <a:Address1_AR>العين مول</a:Address1_AR>
                   <a:Address2>Al Ain Mall</a:Address2>
                   <a:Address2_AR>العين مول</a:Address2_AR>
                   <a:EmiratesID>3</a:EmiratesID>
                   <a:Emirates>Al Ain</a:Emirates>
                   <a:Emirates_AR>العين</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.22236111</a:Latitude>
                   <a:Longitude>55.78181389</a:Longitude>
                   <a:Landmark>Al Ain Mall</a:Landmark>
                   <a:Landmark_AR>العين مول</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>Al Muraba'a</a:Area>
                   <a:AreaID>1047</a:AreaID>
                   <a:Area_AR>المربعة</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:54:49</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>6</a:ServiceID>
                         <a:Title>Johara</a:Title>
                         <a:Title_AR>جوهرة</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:08</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>885</a:LocationID>
                   <a:Title>Al Jimi Ladies Branch</a:Title>
                   <a:Title_AR>فرع الجيمي فرع للسيدات</a:Title_AR>
                   <a:Address1>Madar Medical center</a:Address1>
                   <a:Address1_AR>مركز المدار الطبي</a:Address1_AR>
                   <a:Address2>Madar Medical center</a:Address2>
                   <a:Address2_AR>مركز المدار الطبي</a:Address2_AR>
                   <a:EmiratesID>3</a:EmiratesID>
                   <a:Emirates>Al Ain</a:Emirates>
                   <a:Emirates_AR>العين</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.24305833</a:Latitude>
                   <a:Longitude>55.72019167</a:Longitude>
                   <a:Landmark>Madar Medical center</a:Landmark>
                   <a:Landmark_AR>مركز المدار الطبي</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>Al Jimi</a:Area>
                   <a:AreaID>1040</a:AreaID>
                   <a:Area_AR>الجيمي</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:54:50</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>6</a:ServiceID>
                         <a:Title>Johara</a:Title>
                         <a:Title_AR>جوهرة</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:07</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>886</a:LocationID>
                   <a:Title>Al Yahar Branch / Ladies Branch</a:Title>
                   <a:Title_AR>فرع اليحر</a:Title_AR>
                   <a:Address1>Al Ain Coop</a:Address1>
                   <a:Address1_AR>جمعية العين</a:Address1_AR>
                   <a:Address2>Al Ain Coop</a:Address2>
                   <a:Address2_AR>جمعية العين</a:Address2_AR>
                   <a:EmiratesID>3</a:EmiratesID>
                   <a:Emirates>Al Ain</a:Emirates>
                   <a:Emirates_AR>العين</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.22161</a:Latitude>
                   <a:Longitude>55.546664</a:Longitude>
                   <a:Landmark>Al Ain Coop</a:Landmark>
                   <a:Landmark_AR>جمعية العين</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>Al Yahar</a:Area>
                   <a:AreaID>1029</a:AreaID>
                   <a:Area_AR>اليحر</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:54:50</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:08</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>887</a:LocationID>
                   <a:Title>Al Ain Industrial Branch</a:Title>
                   <a:Title_AR>فرع العين الصناعية</a:Title_AR>
                   <a:Address1>Italian Palace Furnitures</a:Address1>
                   <a:Address1_AR>القصر الإيطالي للمفروشات</a:Address1_AR>
                   <a:Address2>Italian Palace Furnitures</a:Address2>
                   <a:Address2_AR>القصر الإيطالي للمفروشات</a:Address2_AR>
                   <a:EmiratesID>3</a:EmiratesID>
                   <a:Emirates>Al Ain</a:Emirates>
                   <a:Emirates_AR>العين</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.197054</a:Latitude>
                   <a:Longitude>55.75036</a:Longitude>
                   <a:Landmark>Italian Palace Furnitures</a:Landmark>
                   <a:Landmark_AR>القصر الإيطالي للمفروشات</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>AL SANAIYA</a:Area>
                   <a:AreaID>1042</a:AreaID>
                   <a:Area_AR>الصناعية</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:54:51</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:02</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>888</a:LocationID>
                   <a:Title>Al Foah Mall Branch</a:Title>
                   <a:Title_AR>فرع الفوعة مول</a:Title_AR>
                   <a:Address1>Al Foah mall</a:Address1>
                   <a:Address1_AR>الفوعة مول</a:Address1_AR>
                   <a:Address2>Al Foah mall</a:Address2>
                   <a:Address2_AR>الفوعة مول</a:Address2_AR>
                   <a:EmiratesID>3</a:EmiratesID>
                   <a:Emirates>Al Ain</a:Emirates>
                   <a:Emirates_AR>العين</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.34400833</a:Latitude>
                   <a:Longitude>55.79250833</a:Longitude>
                   <a:Landmark>Al Foah mall</a:Landmark>
                   <a:Landmark_AR>الفوعة مول</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 10AM – 10PM</a:Timings>
                   <a:Area>Al Foah</a:Area>
                   <a:AreaID>1048</a:AreaID>
                   <a:Area_AR>الفوعة</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 10 صباحاً الى 10 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:54:51</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:03</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>889</a:LocationID>
                   <a:Title>Boutik mall Branch</a:Title>
                   <a:Title_AR>فرع بوتيك مول</a:Title_AR>
                   <a:Address1>Etisalat Head office Building</a:Address1>
                   <a:Address1_AR>مبنى اتصالات الرئيسي</a:Address1_AR>
                   <a:Address2>Etisalat Head office Building</a:Address2>
                   <a:Address2_AR>مبنى اتصالات الرئيسي</a:Address2_AR>
                   <a:EmiratesID>3</a:EmiratesID>
                   <a:Emirates>Al Ain</a:Emirates>
                   <a:Emirates_AR>العين</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.20478056</a:Latitude>
                   <a:Longitude>55.76194444</a:Longitude>
                   <a:Landmark>Etisalat Head office Building</a:Landmark>
                   <a:Landmark_AR>مبنى اتصالات الرئيسي</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 10AM – 10PM</a:Timings>
                   <a:Area>AL SANAIYA</a:Area>
                   <a:AreaID>1042</a:AreaID>
                   <a:Area_AR>الصناعية</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 10 صباحاً الى 10 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:54:51</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:04</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>890</a:LocationID>
                   <a:Title>Al Wagan Branch</a:Title>
                   <a:Title_AR>فرع الوجن</a:Title_AR>
                   <a:Address1>Industrial area</a:Address1>
                   <a:Address1_AR>المنطقة الصناعية</a:Address1_AR>
                   <a:Address2>Industrial area</a:Address2>
                   <a:Address2_AR>المنطقة الصناعية</a:Address2_AR>
                   <a:EmiratesID>3</a:EmiratesID>
                   <a:Emirates>Al Ain</a:Emirates>
                   <a:Emirates_AR>العين</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>23.640362</a:Latitude>
                   <a:Longitude>55.567765</a:Longitude>
                   <a:Landmark>Industrial area</a:Landmark>
                   <a:Landmark_AR>المنطقة الصناعية</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>Al Wagan</a:Area>
                   <a:AreaID>1034</a:AreaID>
                   <a:Area_AR>الوجن</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:54:52</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:03</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>891</a:LocationID>
                   <a:Title>Al Bustan Center</a:Title>
                   <a:Title_AR>البستان سنتر</a:Title_AR>
                   <a:Address1>Al Nahda Metro Station</a:Address1>
                   <a:Address1_AR>محطة مترو النهدة</a:Address1_AR>
                   <a:Address2>Al Nahda Metro Station</a:Address2>
                   <a:Address2_AR>محطة مترو النهدة</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.27488889</a:Latitude>
                   <a:Longitude>55.36778611</a:Longitude>
                   <a:Landmark>Al Nahda Metro Station</a:Landmark>
                   <a:Landmark_AR>محطة مترو النهدة</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Qusais 1</a:Area>
                   <a:AreaID>1119</a:AreaID>
                   <a:Area_AR>القصيص 1</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:56:31</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:01</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>892</a:LocationID>
                   <a:Title>Al Doori Super Market</a:Title>
                   <a:Title_AR>الدوري سوبر ماركت</a:Title_AR>
                   <a:Address1>Fathima Al Zarooni Mosque</a:Address1>
                   <a:Address1_AR>مسجد فاطمة الزرعوني</a:Address1_AR>
                   <a:Address2>Fathima Al Zarooni Mosque</a:Address2>
                   <a:Address2_AR>مسجد فاطمة الزرعوني</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.282962</a:Latitude>
                   <a:Longitude>55.351755</a:Longitude>
                   <a:Landmark>Fathima Al Zarooni Mosque</a:Landmark>
                   <a:Landmark_AR>مسجد فاطمة الزرعوني</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Hor Al Anz East</a:Area>
                   <a:AreaID>1120</a:AreaID>
                   <a:Area_AR>ديرة</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:56:31</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:02</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>893</a:LocationID>
                   <a:Title>Al Ghurair Center</a:Title>
                   <a:Title_AR>الغرير سنتر</a:Title_AR>
                   <a:Address1>Union Metro Station</a:Address1>
                   <a:Address1_AR>محطة مترو الإتحاد</a:Address1_AR>
                   <a:Address2>Union Metro Station</a:Address2>
                   <a:Address2_AR>محطة مترو الإتحاد</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.26736667</a:Latitude>
                   <a:Longitude>55.31722778</a:Longitude>
                   <a:Landmark>Union Metro Station</a:Landmark>
                   <a:Landmark_AR>محطة مترو الإتحاد</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL MURAQQABAT</a:Area>
                   <a:AreaID>1121</a:AreaID>
                   <a:Area_AR>المرقبات</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:56:32</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:01</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>894</a:LocationID>
                   <a:Title>Al Hana Center</a:Title>
                   <a:Title_AR>مركز الهنا</a:Title_AR>
                   <a:Address1>Satwa Roundabout</a:Address1>
                   <a:Address1_AR>دوار السطوة</a:Address1_AR>
                   <a:Address2>Satwa Roundabout</a:Address2>
                   <a:Address2_AR>دوار السطوة</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.236667</a:Latitude>
                   <a:Longitude>55.28</a:Longitude>
                   <a:Landmark>Satwa Roundabout</a:Landmark>
                   <a:Landmark_AR>دوار السطوة</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Jaffiliya</a:Area>
                   <a:AreaID>1122</a:AreaID>
                   <a:Area_AR>الجافلية</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:56:32</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:00</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>895</a:LocationID>
                   <a:Title>Al Khail Mall</a:Title>
                   <a:Title_AR>الخيل مول</a:Title_AR>
                   <a:Address1>Dubai American Scientific School</a:Address1>
                   <a:Address1_AR>مدرسة دبي الأمريكية العلمية</a:Address1_AR>
                   <a:Address2>Dubai American Scientific School</a:Address2>
                   <a:Address2_AR>مدرسة دبي الأمريكية العلمية</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.148778</a:Latitude>
                   <a:Longitude>55.246472</a:Longitude>
                   <a:Landmark>Dubai American Scientific School</a:Landmark>
                   <a:Landmark_AR>مدرسة دبي الأمريكية العلمية</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL QUOZ 4</a:Area>
                   <a:AreaID>1123</a:AreaID>
                   <a:Area_AR>حي القوز 4</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:56:32</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:22:00</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>896</a:LocationID>
                   <a:Title>Al Khaleej Center</a:Title>
                   <a:Title_AR>الخليج سنتر</a:Title_AR>
                   <a:Address1>Al Fahidie Metro Station</a:Address1>
                   <a:Address1_AR>محطة مترو الفهيدي</a:Address1_AR>
                   <a:Address2>Al Fahidie Metro Station</a:Address2>
                   <a:Address2_AR>محطة مترو الفهيدي</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.25694444</a:Latitude>
                   <a:Longitude>55.29472222</a:Longitude>
                   <a:Landmark>Al Fahidie Metro Station</a:Landmark>
                   <a:Landmark_AR>محطة مترو الفهيدي</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL RAFFA - Dubai</a:Area>
                   <a:AreaID>1124</a:AreaID>
                   <a:Area_AR>الرفاعة - دبي</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:57:25</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:59</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>897</a:LocationID>
                   <a:Title>Al Madina Express</a:Title>
                   <a:Title_AR>المدينة اكسبرس</a:Title_AR>
                   <a:Address1>Al Arqam School</a:Address1>
                   <a:Address1_AR>مدرسة الأرقم</a:Address1_AR>
                   <a:Address2>Al Arqam School</a:Address2>
                   <a:Address2_AR>مدرسة الأرقم</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.11174722</a:Latitude>
                   <a:Longitude>55.18877778</a:Longitude>
                   <a:Landmark>Al Arqam School</a:Landmark>
                   <a:Landmark_AR>مدرسة الأرقم</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Barsha 1</a:Area>
                   <a:AreaID>1125</a:AreaID>
                   <a:Area_AR>البرشاء 1</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:57:26</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:54</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>898</a:LocationID>
                   <a:Title>Jebel Ali Mall</a:Title>
                   <a:Title_AR>جبل علي مول</a:Title_AR>
                   <a:Address1>Nuzul community center</a:Address1>
                   <a:Address1_AR>نزل كوميونيتي سنتر</a:Address1_AR>
                   <a:Address2>Nuzul community center</a:Address2>
                   <a:Address2_AR>نزل كوميونيتي سنتر</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.005692</a:Latitude>
                   <a:Longitude>55.103565</a:Longitude>
                   <a:Landmark>Nuzul community center</a:Landmark>
                   <a:Landmark_AR>نزل كوميونيتي سنتر</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>JEBEL ALI INDUSTRIAL AREA</a:Area>
                   <a:AreaID>1126</a:AreaID>
                   <a:Area_AR>جبل علي منطقة صناعية</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:57:26</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:55</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>899</a:LocationID>
                   <a:Title>Al Manal Centre</a:Title>
                   <a:Title_AR>مركز المنال</a:Title_AR>
                   <a:Address1>Al Ghurair Mosque</a:Address1>
                   <a:Address1_AR>مسجد الغرير</a:Address1_AR>
                   <a:Address2>Al Ghurair Mosque</a:Address2>
                   <a:Address2_AR>مسجد الغرير</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.270833</a:Latitude>
                   <a:Longitude>55.305278</a:Longitude>
                   <a:Landmark>Al Ghurair Mosque</a:Landmark>
                   <a:Landmark_AR>مسجد الغرير</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Naif</a:Area>
                   <a:AreaID>1127</a:AreaID>
                   <a:Area_AR>نايف</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:57:28</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:54</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>900</a:LocationID>
                   <a:Title>Al Maya Super Market</a:Title>
                   <a:Title_AR>المايا سوبر ماركت</a:Title_AR>
                   <a:Address1>Satwa Post Office</a:Address1>
                   <a:Address1_AR>مكتب البريد السطوة</a:Address1_AR>
                   <a:Address2>Satwa Post Office</a:Address2>
                   <a:Address2_AR>مكتب البريد السطوة</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.22970833</a:Latitude>
                   <a:Longitude>55.27269722</a:Longitude>
                   <a:Landmark>Satwa Post Office</a:Landmark>
                   <a:Landmark_AR>مكتب البريد السطوة</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Bada'a</a:Area>
                   <a:AreaID>1128</a:AreaID>
                   <a:Area_AR>البدع</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:57:27</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:55</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>901</a:LocationID>
                   <a:Title>Al Maya Super Market</a:Title>
                   <a:Title_AR>المايا سوبر ماركت</a:Title_AR>
                   <a:Address1>Dreams Tower</a:Address1>
                   <a:Address1_AR>برج الاحلام</a:Address1_AR>
                   <a:Address2>Dreams Tower</a:Address2>
                   <a:Address2_AR>برج الاحلام</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.070278</a:Latitude>
                   <a:Longitude>55.136099</a:Longitude>
                   <a:Landmark>Dreams Tower</a:Landmark>
                   <a:Landmark_AR>برج الاحلام</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Dubai Marina</a:Area>
                   <a:AreaID>1129</a:AreaID>
                   <a:Area_AR>دبي مارينا</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:57:28</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:53</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>902</a:LocationID>
                   <a:Title>Al Qouz Mall</a:Title>
                   <a:Title_AR>القوز مول</a:Title_AR>
                   <a:Address1>Q Express</a:Address1>
                   <a:Address1_AR>كيو اكسبرس</a:Address1_AR>
                   <a:Address2>Q Express</a:Address2>
                   <a:Address2_AR>كيو اكسبرس</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.122868</a:Latitude>
                   <a:Longitude>55.222583</a:Longitude>
                   <a:Landmark>Q Express</a:Landmark>
                   <a:Landmark_AR>كيو اكسبرس</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL QUOZ INDUSTRIAL AREA 3</a:Area>
                   <a:AreaID>1130</a:AreaID>
                   <a:Area_AR>منقطة القوز الصناعية 3</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:57:28</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:53</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>903</a:LocationID>
                   <a:Title>Al Wasl Vehicle Testing Center</a:Title>
                   <a:Title_AR>مركز واصل لفحص السيارات</a:Title_AR>
                   <a:Address1>Belhasa Driving Center</a:Address1>
                   <a:Address1_AR>بلحصا لتعليم قيادة السيارات</a:Address1_AR>
                   <a:Address2>Belhasa Driving Center</a:Address2>
                   <a:Address2_AR>بلحصا لتعليم قيادة السيارات</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.215</a:Latitude>
                   <a:Longitude>55.32</a:Longitude>
                   <a:Landmark>Belhasa Driving Center</a:Landmark>
                   <a:Landmark_AR>بلحصا لتعليم قيادة السيارات</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Jaddaf</a:Area>
                   <a:AreaID>1131</a:AreaID>
                   <a:Area_AR>الجداف</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:57:29</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:52</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>904</a:LocationID>
                   <a:Title>Ansar Gallery</a:Title>
                   <a:Title_AR>أنصار غاليري</a:Title_AR>
                   <a:Address1>Khalid Bin Al Waleed St</a:Address1>
                   <a:Address1_AR>شارع خالد بن الوليد</a:Address1_AR>
                   <a:Address2>Khalid Bin Al Waleed St</a:Address2>
                   <a:Address2_AR>شارع خالد بن الوليد</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.25216667</a:Latitude>
                   <a:Longitude>55.30872222</a:Longitude>
                   <a:Landmark>Khalid Bin Al Waleed St</a:Landmark>
                   <a:Landmark_AR>شارع خالد بن الوليد</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Karama</a:Area>
                   <a:AreaID>1132</a:AreaID>
                   <a:Area_AR>الكرامة</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:57:29</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:52</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>905</a:LocationID>
                   <a:Title>Arabian
     Center</a:Title>
                   <a:Title_AR>أرابيان سنتر</a:Title_AR>
                   <a:Address1>Mirdif Private School</a:Address1>
                   <a:Address1_AR>مدرسة مردف الخاصة</a:Address1_AR>
                   <a:Address2>Mirdif Private School</a:Address2>
                   <a:Address2_AR>مدرسة مردف الخاصة</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.235278</a:Latitude>
                   <a:Longitude>55.435556</a:Longitude>
                   <a:Landmark>Mirdif Private School</a:Landmark>
                   <a:Landmark_AR>مدرسة مردف الخاصة</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Mizhar</a:Area>
                   <a:AreaID>1133</a:AreaID>
                   <a:Area_AR>المزهر</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:57:29</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:53</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>906</a:LocationID>
                   <a:Title>Aswaaq Super Market</a:Title>
                   <a:Title_AR>أسواق سوبر ماركت</a:Title_AR>
                   <a:Address1>Sheikh Saoud Villas</a:Address1>
                   <a:Address1_AR>فلل الشيخ سعود</a:Address1_AR>
                   <a:Address2>Sheikh Saoud Villas</a:Address2>
                   <a:Address2_AR>فلل الشيخ سعود</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.105877</a:Latitude>
                   <a:Longitude>55.168989</a:Longitude>
                   <a:Landmark>Sheikh Saoud Villas</a:Landmark>
                   <a:Landmark_AR>فلل الشيخ سعود</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Safouh</a:Area>
                   <a:AreaID>1134</a:AreaID>
                   <a:Area_AR>الصفوح</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:57:30</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:49</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>907</a:LocationID>
                   <a:Title>Aswaaq Super Market</a:Title>
                   <a:Title_AR>أسواق سوبر ماركت</a:Title_AR>
                   <a:Address1>Al Warqa'a Grand Mosque</a:Address1>
                   <a:Address1_AR>مسجد الورقاء الكبير</a:Address1_AR>
                   <a:Address2>Al Warqa'a Grand Mosque</a:Address2>
                   <a:Address2_AR>مسجد الورقاء الكبير</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.192778</a:Latitude>
                   <a:Longitude>55.410556</a:Longitude>
                   <a:Landmark>Al Warqa'a Grand Mosque</a:Landmark>
                   <a:Landmark_AR>مسجد الورقاء الكبير</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL WARQA 2</a:Area>
                   <a:AreaID>1049</a:AreaID>
                   <a:Area_AR>الورقاء 2</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:57:30</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:53</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>908</a:LocationID>
                   <a:Title>Aswaaq Super Market</a:Title>
                   <a:Title_AR>أسواق سوبر ماركت</a:Title_AR>
                   <a:Address1>Emarat Petroluem station</a:Address1>
                   <a:Address1_AR>محطة بترول الإمارات</a:Address1_AR>
                   <a:Address2>Emarat Petroluem station</a:Address2>
                   <a:Address2_AR>محطة بترول الإمارات</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.194444</a:Latitude>
                   <a:Longitude>55.383056</a:Longitude>
                   <a:Landmark>Emarat Petroluem station</a:Landmark>
                   <a:Landmark_AR>محطة بترول الإمارات</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Nad Al Hamar</a:Area>
                   <a:AreaID>1050</a:AreaID>
                   <a:Area_AR>ند الحمر</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:57:31</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:49</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>909</a:LocationID>
                   <a:Title>Azhar Al Madina Hyper Market</a:Title>
                   <a:Title_AR>هايبرماركت أزهار المدينة</a:Title_AR>
                   <a:Address1>First security group</a:Address1>
                   <a:Address1_AR>فيرست سكيوريتي جروب</a:Address1_AR>
                   <a:Address2>First security group</a:Address2>
                   <a:Address2_AR>فيرست سكيوريتي جروب</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.135171</a:Latitude>
                   <a:Longitude>55.253522</a:Longitude>
                   <a:Landmark>First security group</a:Landmark>
                   <a:Landmark_AR>فيرست سكيوريتي جروب</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL QUOZ INDUSTRIAL AREA 2</a:Area>
                   <a:AreaID>1051</a:AreaID>
                   <a:Area_AR>منطقة القوز الصناعية 2</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:57:31</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:48</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>910</a:LocationID>
                   <a:Title>Azhar Al Madina Hypermarket, Sonapur</a:Title>
                   <a:Title_AR>هايبرماركت أزهار المدينة سونابور</a:Title_AR>
                   <a:Address1>Madina Supermarket Bus Stop</a:Address1>
                   <a:Address1_AR>محطة باصاتسوبرماركت المدينة</a:Address1_AR>
                   <a:Address2>Madina Supermarket Bus Stop</a:Address2>
                   <a:Address2_AR>محطة باصاتسوبرماركت المدينة</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.265208</a:Latitude>
                   <a:Longitude>55.425295</a:Longitude>
                   <a:Landmark>Madina Supermarket Bus Stop</a:Landmark>
                   <a:Landmark_AR>محطة باصاتسوبرماركت المدينة</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Muhaisnah</a:Area>
                   <a:AreaID>1052</a:AreaID>
                   <a:Area_AR>محيصنه</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:57:31</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:48</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>911</a:LocationID>
                   <a:Title>Barsha Police Station</a:Title>
                   <a:Title_AR>مركز شرطة البرشاء</a:Title_AR>
                   <a:Address1>Al Barsha Licensing Department</a:Address1>
                   <a:Address1_AR>مركز مرور البرشاء</a:Address1_AR>
                   <a:Address2>Al Barsha Licensing Department</a:Address2>
                   <a:Address2_AR>مركز مرور البرشاء</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.123611</a:Latitude>
                   <a:Longitude>55.206111</a:Longitude>
                   <a:Landmark>Al Barsha Licensing Department</a:Landmark>
                   <a:Landmark_AR>مركز مرور البرشاء</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL QUOZ INDUSTRIAL AREA 3</a:Area>
                   <a:AreaID>1130</a:AreaID>
                   <a:Area_AR>منقطة القوز الصناعية 3</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:57:32</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:47</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>912</a:LocationID>
                   <a:Title>Carawan Super Market</a:Title>
                   <a:Title_AR>سوبرماركت الكروان</a:Title_AR>
                   <a:Address1>Al Habtoor Motors Service Center</a:Address1>
                   <a:Address1_AR>مركز خدمة الحبتور للسيارات</a:Address1_AR>
                   <a:Address2>Al Habtoor Motors Service Center</a:Address2>
                   <a:Address2_AR>مركز خدمة الحبتور للسيارات</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.975633</a:Latitude>
                   <a:Longitude>55.168787</a:Longitude>
                   <a:Landmark>Al Habtoor Motors Service Center</a:Landmark>
                   <a:Landmark_AR>مركز خدمة الحبتور للسيارات</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>DUBAI INVESTMENTS PARK</a:Area>
                   <a:AreaID>1053</a:AreaID>
                   <a:Area_AR>مجمع دبي للإستثمار</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:57:32</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:47</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>913</a:LocationID>
                   <a:Title>Carrefour</a:Title>
                   <a:Title_AR>كارفور</a:Title_AR>
                   <a:Address1>Al Ghubaiba Bus Station</a:Address1>
                   <a:Address1_AR>محطة الغبيبة للباصات</a:Address1_AR>
                   <a:Address2>Al Ghubaiba Bus Station</a:Address2>
                   <a:Address2_AR>محطة الغبيبة للباصات</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.263889</a:Latitude>
                   <a:Longitude>55.286667</a:Longitude>
                   <a:Landmark>Al Ghubaiba Bus Station</a:Landmark>
                   <a:Landmark_AR>محطة الغبيبة للباصات</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Ghubaiba</a:Area>
                   <a:AreaID>1054</a:AreaID>
                   <a:Area_AR>الغبيبة</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:57:32</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:48</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>914</a:LocationID>
                   <a:Title>Choithram</a:Title>
                   <a:Title_AR>شويترام</a:Title_AR>
                   <a:Address1>Dubai Civil Aviation College</a:Address1>
                   <a:Address1_AR>هيئة دبي للطيران المدني</a:Address1_AR>
                   <a:Address2>Dubai Civil Aviation College</a:Address2>
                   <a:Address2_AR>هيئة دبي للطيران المدني</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.243611</a:Latitude>
                   <a:Longitude>55.3475</a:Longitude>
                   <a:Landmark>Dubai Civil Aviation College</a:Landmark>
                   <a:Landmark_AR>هيئة دبي للطيران المدني</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Garhoud</a:Area>
                   <a:AreaID>1055</a:AreaID>
                   <a:Area_AR>القرهود</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:57:33</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:46</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>915</a:LocationID>
                   <a:Title>Deira City Center</a:Title>
                   <a:Title_AR>سيتي سنتر ديرة</a:Title_AR>
                   <a:Address1>Deira City Center metro station</a:Address1>
                   <a:Address1_AR>محطة ميترو ديرة سيتي سنتر</a:Address1_AR>
                   <a:Address2>Deira City Center metro station</a:Address2>
                   <a:Address2_AR>محطة ميترو ديرة سيتي سنتر</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.25228</a:Latitude>
                   <a:Longitude>55.332966</a:Longitude>
                   <a:Landmark>Deira City Center metro station</a:Landmark>
                   <a:Landmark_AR>محطة ميترو ديرة سيتي سنتر</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Port Saeed</a:Area>
                   <a:AreaID>1056</a:AreaID>
                   <a:Area_AR>بورت سعيد</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:57:33</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:47</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>916</a:LocationID>
                   <a:Title>Deira Fish Market</a:Title>
                   <a:Title_AR>سوق السمك</a:Title_AR>
                   <a:Address1>Gold Center</a:Address1>
                   <a:Address1_AR>مركز الذهب</a:Address1_AR>
                   <a:Address2>Gold Center</a:Address2>
                   <a:Address2_AR>مركز الذهب</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.275</a:Latitude>
                   <a:Longitude>55.298611</a:Longitude>
                   <a:Landmark>Gold Center</a:Landmark>
                   <a:Landmark_AR>مركز الذهب</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Corniche Deira</a:Area>
                   <a:AreaID>1057</a:AreaID>
                   <a:Area_AR>كورنيش ديرة</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:57:33</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:48</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>917</a:LocationID>
                   <a:Title>Deira Gold Center</a:Title>
                   <a:Title_AR>مركز الذهب</a:Title_AR>
                   <a:Address1>Dubai Fish Market</a:Address1>
                   <a:Address1_AR>سوق السمك دبي</a:Address1_AR>
                   <a:Address2>Dubai Fish Market</a:Address2>
                   <a:Address2_AR>سوق السمك دبي</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.273626</a:Latitude>
                   <a:Longitude>55.300008</a:Longitude>
                   <a:Landmark>Dubai Fish Market</a:Landmark>
                   <a:Landmark_AR>سوق السمك دبي</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Sabkha</a:Area>
                   <a:AreaID>1058</a:AreaID>
                   <a:Area_AR>السبخة</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:57:34</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:41</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>918</a:LocationID>
                   <a:Title>Department of Finance</a:Title>
                   <a:Title_AR>الدائرة المالية</a:Title_AR>
                   <a:Address1>Dubai Museum</a:Address1>
                   <a:Address1_AR>متحف دبي</a:Address1_AR>
                   <a:Address2>Dubai Museum</a:Address2>
                   <a:Address2_AR>متحف دبي</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.264223</a:Latitude>
                   <a:Longitude>55.297688</a:Longitude>
                   <a:Landmark>Dubai Museum</a:Landmark>
                   <a:Landmark_AR>متحف دبي</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Bur Dubai AL SOUQE AL KABEER</a:Area>
                   <a:AreaID>1059</a:AreaID>
                   <a:Area_AR>بر دبي السوق الكبير</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:57:34</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:41</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>919</a:LocationID>
                   <a:Title>Dubai International Airport Terminal 1 Duty Free Concourse C Departure</a:Title>
                   <a:Title_AR>مطار دبي الدولي  المبنى 1 المنطقة الحرة كونكورس C</a:Title_AR>
                   <a:Address1>Terminal 1</a:Address1>
                   <a:Address1_AR>المبنى رقم 1</a:Address1_AR>
                   <a:Address2>Terminal 1</a:Address2>
                   <a:Address2_AR>المبنى رقم 1</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.251667</a:Latitude>
                   <a:Longitude>55.353333</a:Longitude>
                   <a:Landmark>Terminal 1</a:Landmark>
                   <a:Landmark_AR>المبنى رقم 1</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Dubai International Airport</a:Area>
                   <a:AreaID>1060</a:AreaID>
                   <a:Area_AR>مطار دبي الدولي</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:57:35</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:40</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>920</a:LocationID>
                   <a:Title>Dubai International Airport Terminal 2  Departure Hall</a:Title>
                   <a:Title_AR>مطار دبي الدولي  المبنى 2 صالة مغادرين</a:Title_AR>
                   <a:Address1>Dubai Airport</a:Address1>
                   <a:Address1_AR>مطار دبي</a:Address1_AR>
                   <a:Address2>Dubai Airport</a:Address2>
                   <a:Address2_AR>مطار دبي</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.25601667</a:Latitude>
                   <a:Longitude>55.38275</a:Longitude>
                   <a:Landmark>Dubai Airport</a:Landmark>
                   <a:Landmark_AR>مطار دبي</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Dubai International Airport</a:Area>
                   <a:AreaID>1060</a:AreaID>
                   <a:Area_AR>مطار دبي الدولي</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:57:35</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:41</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>921</a:LocationID>
                   <a:Title>Dubai International Airport Terminal 3 Durty Free  Concourse B Departure hall</a:Title>
                   <a:Title_AR>مطار دبي الدولي   المبنى  3 كونكرس B صالة المغادرين</a:Title_AR>
                   <a:Address1>Dubai International Airport Terminal 3</a:Address1>
                   <a:Address1_AR>مطار دبي - المبنى رقم 3</a:Address1_AR>
                   <a:Address2>Dubai International Airport Terminal 3</a:Address2>
                   <a:Address2_AR>مطار دبي - المبنى رقم 3</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.25042778</a:Latitude>
                   <a:Longitude>55.35811111</a:Longitude>
                   <a:Landmark>Dubai International Airport Terminal 3</a:Landmark>
                   <a:Landmark_AR>مطار دبي - المبنى رقم 3</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Dubai International Airport</a:Area>
                   <a:AreaID>1060</a:AreaID>
                   <a:Area_AR>مطار دبي الدولي</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:57:35</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:42</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>922</a:LocationID>
                   <a:Title>Dubai Festival City Mall</a:Title>
                   <a:Title_AR>دبي فيستيفال سيتي مول</a:Title_AR>
                   <a:Address1>Dubai Festival City</a:Address1>
                   <a:Address1_AR>دبي فيستيفال سيتي</a:Address1_AR>
                   <a:Address2>Dubai Festival City</a:Address2>
                   <a:Address2_AR>دبي فيستيفال سيتي</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.221944</a:Latitude>
                   <a:Longitude>55.353333</a:Longitude>
                   <a:Landmark>Dubai Festival City</a:Landmark>
                   <a:Landmark_AR>دبي فيستيفال سيتي</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Dubai Festival City</a:Area>
                   <a:AreaID>1061</a:AreaID>
                   <a:Area_AR>دبي فيستيفال سيتي</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:57:36</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:39</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>923</a:LocationID>
                   <a:Title>Dubai Mall</a:Title>
                   <a:Title_AR>دبي مول</a:Title_AR>
                   <a:Address1>Dubai Mall</a:Address1>
                   <a:Address1_AR>دبي مول</a:Address1_AR>
                   <a:Address2>Dubai Mall</a:Address2>
                   <a:Address2_AR>دبي مول</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.1975</a:Latitude>
                   <a:Longitude>55.280833</a:Longitude>
                   <a:Landmark>Dubai Mall</a:Landmark>
                   <a:Landmark_AR>دبي مول</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Down Town Dubai</a:Area>
                   <a:AreaID>1062</a:AreaID>
                   <a:Area_AR>وسط مدينة دبي</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:57:36</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:40</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>924</a:LocationID>
                   <a:Title>Dubai Prosecution - Traffic Dept Tawar</a:Title>
                   <a:Title_AR>نيابة دبي - إدارة المرور الطوار</a:Title_AR>
                   <a:Address1>Dubai Police New Head Quarters</a:Address1>
                   <a:Address1_AR>مبنى قيادة شرطة دبي</a:Address1_AR>
                   <a:Address2>Dubai Police New Head Quarters</a:Address2>
                   <a:Address2_AR>مبنى قيادة شرطة دبي</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.270556</a:Latitude>
                   <a:Longitude>55.353333</a:Longitude>
                   <a:Landmark>Dubai Police New Head Quarters</a:Landmark>
                   <a:Landmark_AR>مبنى قيادة شرطة دبي</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Twar 1</a:Area>
                   <a:AreaID>1063</a:AreaID>
                   <a:Area_AR>الطوار 1</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:57:36</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:40</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>925</a:LocationID>
                   <a:Title>Dubai Prosecution Head office</a:Title>
                   <a:Title_AR>نيابة دبي المكتب الرئيسي</a:Title_AR>
                   <a:Address1>Dubai Courts</a:Address1>
                   <a:Address1_AR>محاكم دبي</a:Address1_AR>
                   <a:Address2>Dubai Courts</a:Address2>
                   <a:Address2_AR>محاكم دبي</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.246944</a:Latitude>
                   <a:Longitude>55.322222</a:Longitude>
                   <a:Landmark>Dubai Courts</a:Landmark>
                   <a:Landmark_AR>محاكم دبي</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>UMM HURAIR 2</a:Area>
                   <a:AreaID>1064</a:AreaID>
                   <a:Area_AR>2 أم هرير</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:57:37</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:40</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>926</a:LocationID>
                   <a:Title>EMARAT Petroleum station</a:Title>
                   <a:Title_AR>محطة بترول الإمارات</a:Title_AR>
                   <a:Address1>Dubai Camel Racing Club</a:Address1>
                   <a:Address1_AR>نادي دبي لسباقات الهجن</a:Address1_AR>
                   <a:Address2>Dubai Camel Racing Club</a:Address2>
                   <a:Address2_AR>نادي دبي لسباقات الهجن</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.01611111</a:Latitude>
                   <a:Longitude>55.45571111</a:Longitude>
                   <a:Landmark>Dubai Camel Racing Club</a:Landmark>
                   <a:Landmark_AR>نادي دبي لسباقات الهجن</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Dubai Al Ain Road</a:Area>
                   <a:AreaID>1065</a:AreaID>
                   <a:Area_AR>طريق دبي  العين</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:57:37</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:39</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>927</a:LocationID>
                   <a:Title>EMARAT Petroleum station</a:Title>
                   <a:Title_AR>محطة بترول الإمارات</a:Title_AR>
                   <a:Address1>Majid Al Futtaim</a:Address1>
                   <a:Address1_AR>ماجد الفطيم</a:Address1_AR>
                   <a:Address2>Majid Al Futtaim</a:Address2>
                   <a:Address2_AR>ماجد الفطيم</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.276667</a:Latitude>
                   <a:Longitude>55.313889</a:Longitude>
                   <a:Landmark>Majid Al Futtaim</a:Landmark>
                   <a:Landmark_AR>ماجد الفطيم</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL Murar</a:Area>
                   <a:AreaID>1066</a:AreaID>
                   <a:Area_AR>المرر</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:57:38</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:32</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>928</a:LocationID>
                   <a:Title>EMARAT Petroleum station</a:Title>
                   <a:Title_AR>محطة بترول الإمارات</a:Title_AR>
                   <a:Address1>Sheikh Mohammad Bin Zayed Rd</a:Address1>
                   <a:Address1_AR>شارع الشيخ محمد بن زايد</a:Address1_AR>
                   <a:Address2>Sheikh Mohammad Bin Zayed Rd</a:Address2>
                   <a:Address2_AR>شارع الشيخ محمد بن زايد</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.058333</a:Latitude>
                   <a:Longitude>55.264444</a:Longitude>
                   <a:Landmark>Sheikh Mohammad Bin Zayed Rd</a:Landmark>
                   <a:Landmark_AR>شارع الشيخ محمد بن زايد</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Arabian Ranches</a:Area>
                   <a:AreaID>1067</a:AreaID>
                   <a:Area_AR>المرابع العربية</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:57:38</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:31</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>929</a:LocationID>
                   <a:Title>EMARAT Petroleum station</a:Title>
                   <a:Title_AR>محطة بترول الإمارات</a:Title_AR>
                   <a:Address1>Rami Royal hotel</a:Address1>
                   <a:Address1_AR>فندق رامي رويال</a:Address1_AR>
                   <a:Address2>Rami Royal hotel</a:Address2>
                   <a:Address2_AR>فندق رامي رويال</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.248972</a:Latitude>
                   <a:Longitude>55.312944</a:Longitude>
                   <a:Landmark>Rami Royal hotel</a:Landmark>
                   <a:Landmark_AR>فندق رامي رويال</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Karama</a:Area>
                   <a:AreaID>1132</a:AreaID>
                   <a:Area_AR>الكرامة</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:57:38</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:31</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>930</a:LocationID>
                   <a:Title>EMARAT Petroleum station</a:Title>
                   <a:Title_AR>محطة بترول الإمارات</a:Title_AR>
                   <a:Address1>Ibn Battuta mall</a:Address1>
                   <a:Address1_AR>ابن بطوطة مول</a:Address1_AR>
                   <a:Address2>Ibn Battuta mall</a:Address2>
                   <a:Address2_AR>ابن بطوطة مول</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.03223056</a:Latitude>
                   <a:Longitude>55.10545556</a:Longitude>
                   <a:Landmark>Ibn Battuta mall</a:Landmark>
                   <a:Landmark_AR>ابن بطوطة مول</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>JEBEL ALI VILLAGE</a:Area>
                   <a:AreaID>1068</a:AreaID>
                   <a:Area_AR>قرية جبل علي</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:57:39</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:30</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>931</a:LocationID>
                   <a:Title>EMARAT Petroleum station</a:Title>
                   <a:Title_AR>محطة بترول الإمارات</a:Title_AR>
                   <a:Address1>Dubai - Hatta Rd</a:Address1>
                   <a:Address1_AR>شارع دبي - حتا</a:Address1_AR>
                   <a:Address2>Dubai - Hatta Rd</a:Address2>
                   <a:Address2_AR>شارع دبي - حتا</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.03472222</a:Latitude>
                   <a:Longitude>55.59333333</a:Longitude>
                   <a:Landmark>Dubai - Hatta Rd</a:Landmark>
                   <a:Landmark_AR>شارع دبي - حتا</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Lahbab</a:Area>
                   <a:AreaID>1069</a:AreaID>
                   <a:Area_AR>لهباب</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:57:39</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:30</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>932</a:LocationID>
                   <a:Title>Emirates Cooperative Society</a:Title>
                   <a:Title_AR>جمعية الإمارات التعاونية</a:Title_AR>
                   <a:Address1>Al Tawar 3 Park</a:Address1>
                   <a:Address1_AR>حديقة الطوار 3</a:Address1_AR>
                   <a:Address2>Al Tawar 3 Park</a:Address2>
                   <a:Address2_AR>حديقة الطوار 3</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.255278</a:Latitude>
                   <a:Longitude>55.397222</a:Longitude>
                   <a:Landmark>Al Tawar 3 Park</a:Landmark>
                   <a:Landmark_AR>حديقة الطوار 3</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Twar 3</a:Area>
                   <a:AreaID>1070</a:AreaID>
                   <a:Area_AR>الطوار 3</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:57:39</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:31</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>933</a:LocationID>
                   <a:Title>Emirates Cooperative Society</a:Title>
                   <a:Title_AR>جمعية الإمارات التعاونية</a:Title_AR>
                   <a:Address1>Oud Almuteena Medical Center</a:Address1>
                   <a:Address1_AR>مركز عود المطينة الطبي</a:Address1_AR>
                   <a:Address2>Oud Almuteena Medical Center</a:Address2>
                   <a:Address2_AR>مركز عود المطينة الطبي</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.261725</a:Latitude>
                   <a:Longitude>55.44136</a:Longitude>
                   <a:Landmark>Oud Almuteena Medical Center</a:Landmark>
                   <a:Landmark_AR>مركز عود المطينة الطبي</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Oud Al Muteena</a:Area>
                   <a:AreaID>1071</a:AreaID>
                   <a:Area_AR>عود المطينة</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:57:40</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:29</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>934</a:LocationID>
                   <a:Title>ENOC Petroleum Station</a:Title>
                   <a:Title_AR>محطة بترول إينوك</a:Title_AR>
                   <a:Address1>Al Mizhar Health Center</a:Address1>
                   <a:Address1_AR>مركز المزهر الطبي</a:Address1_AR>
                   <a:Address2>Al Mizhar Health Center</a:Address2>
                   <a:Address2_AR>مركز المزهر الطبي</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.247886</a:Latitude>
                   <a:Longitude>55.453486</a:Longitude>
                   <a:Landmark>Al Mizhar Health Center</a:Landmark>
                   <a:Landmark_AR>مركز المزهر الطبي</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Mizhar</a:Area>
                   <a:AreaID>1133</a:AreaID>
                   <a:Area_AR>المزهر</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:57:40</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:30</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>935</a:LocationID>
                   <a:Title>ENOC Petroleum Station</a:Title>
                   <a:Title_AR>محطة بترول إينوك</a:Title_AR>
                   <a:Address1>Sheikh Mohammad Bin Zayed Rd</a:Address1>
                   <a:Address1_AR>شارع الشيخ محمد بن زايد</a:Address1_AR>
                   <a:Address2>Sheikh Mohammad Bin Zayed Rd</a:Address2>
                   <a:Address2_AR>شارع الشيخ محمد بن زايد</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.059167</a:Latitude>
                   <a:Longitude>55.285556</a:Longitude>
                   <a:Landmark>Sheikh Mohammad Bin Zayed Rd</a:Landmark>
                   <a:Landmark_AR>شارع الشيخ محمد بن زايد</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Arabian Ranches</a:Area>
                   <a:AreaID>1067</a:AreaID>
                   <a:Area_AR>المرابع العربية</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:57:40</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:31</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>936</a:LocationID>
                   <a:Title>ENOC Petroleum Station</a:Title>
                   <a:Title_AR>محطة بترول إينوك</a:Title_AR>
                   <a:Address1>District 2</a:Address1>
                   <a:Address1_AR>المنطقة رقم 2</a:Address1_AR>
                   <a:Address2>District 2</a:Address2>
                   <a:Address2_AR>المنطقة رقم 2</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.038333</a:Latitude>
                   <a:Longitude>55.181389</a:Longitude>
                   <a:Landmark>District 2</a:Landmark>
                   <a:Landmark_AR>المنطقة رقم 2</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Jumeirah Village Triangle</a:Area>
                   <a:AreaID>1072</a:AreaID>
                   <a:Area_AR>مثلث قرية الجميرا</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:57:41</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:25</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>937</a:LocationID>
                   <a:Title>ENOC Petroleum Station</a:Title>
                   <a:Title_AR>محطة بترول إينوك</a:Title_AR>
                   <a:Address1>Ras Al Khor Road</a:Address1>
                   <a:Address1_AR>شارع راس الخور</a:Address1_AR>
                   <a:Address2>Ras Al Khor Road</a:Address2>
                   <a:Address2_AR>شارع راس الخور</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.186944</a:Latitude>
                   <a:Longitude>55.361667</a:Longitude>
                   <a:Landmark>Ras Al Khor Road</a:Landmark>
                   <a:Landmark_AR>شارع راس الخور</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Ras Al Khor Industrial area</a:Area>
                   <a:AreaID>1073</a:AreaID>
                   <a:Area_AR>منطقة رأس الخور الصناعية</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:57:41</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:29</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>938</a:LocationID>
                   <a:Title>ENOC Petroleum Station</a:Title>
                   <a:Title_AR>محطة بترول إينوك</a:Title_AR>
                   <a:Address1>Oud Metha Rd</a:Address1>
                   <a:Address1_AR>شارع عود ميثاء</a:Address1_AR>
                   <a:Address2>Oud Metha Rd</a:Address2>
                   <a:Address2_AR>شارع عود ميثاء</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.219167</a:Latitude>
                   <a:Longitude>55.313611</a:Longitude>
                   <a:Landmark>Oud Metha Rd</a:Landmark>
                   <a:Landmark_AR>شارع عود ميثاء</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>ZA'ABEEL 1</a:Area>
                   <a:AreaID>1074</a:AreaID>
                   <a:Area_AR>1 زعبيل</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:57:42</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:24</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>939</a:LocationID>
                   <a:Title>ENOC Petroleum Station</a:Title>
                   <a:Title_AR>محطة بترول إينوك</a:Title_AR>
                   <a:Address1>Jumeirah Road</a:Address1>
                   <a:Address1_AR>شارع جميرا</a:Address1_AR>
                   <a:Address2>Jumeirah Road</a:Address2>
                   <a:Address2_AR>شارع جميرا</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.169517</a:Latitude>
                   <a:Longitude>55.215343</a:Longitude>
                   <a:Landmark>Jumeirah Road</a:Landmark>
                   <a:Landmark_AR>شارع جميرا</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>UMM SUQEIM</a:Area>
                   <a:AreaID>1075</a:AreaID>
                   <a:Area_AR>أم سقيم</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:57:42</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:24</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>940</a:LocationID>
                   <a:Title>ENOC Petroleum Station</a:Title>
                   <a:Title_AR>محطة بترول إينوك</a:Title_AR>
                   <a:Address1>Oud Metha Rd</a:Address1>
                   <a:Address1_AR>شارع عود ميثاء</a:Address1_AR>
                   <a:Address2>Oud Metha Rd</a:Address2>
                   <a:Address2_AR>شارع عود ميثاء</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.213056</a:Latitude>
                   <a:Longitude>55.314722</a:Longitude>
                   <a:Landmark>Oud Metha Rd</a:Landmark>
                   <a:Landmark_AR>شارع عود ميثاء</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Jaddaf</a:Area>
                   <a:AreaID>1131</a:AreaID>
                   <a:Area_AR>الجداف</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:58:31</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:24</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>941</a:LocationID>
                   <a:Title>ENOC Petroleum Station</a:Title>
                   <a:Title_AR>محطة بترول إينوك</a:Title_AR>
                   <a:Address1>Lulu Hypermarket</a:Address1>
                   <a:Address1_AR>لولو هايبرماركت</a:Address1_AR>
                   <a:Address2>Lulu Hypermarket</a:Address2>
                   <a:Address2_AR>لولو هايبرماركت</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.118043</a:Latitude>
                   <a:Longitude>55.208076</a:Longitude>
                   <a:Landmark>Lulu Hypermarket</a:Landmark>
                   <a:Landmark_AR>لولو هايبرماركت</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Barsha 1</a:Area>
                   <a:AreaID>1125</a:AreaID>
                   <a:Area_AR>البرشاء 1</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:58:31</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:25</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>942</a:LocationID>
                   <a:Title>ENOC Petroleum Station</a:Title>
                   <a:Title_AR>محطة بترول إينوك</a:Title_AR>
                   <a:Address1>Sheikh Mohammad Bin Zayed Rd</a:Address1>
                   <a:Address1_AR>شارع الشيخ محمد بن زايد</a:Address1_AR>
                   <a:Address2>Sheikh Mohammad Bin Zayed Rd</a:Address2>
                   <a:Address2_AR>شارع الشيخ محمد بن زايد</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.133056</a:Latitude>
                   <a:Longitude>55.38</a:Longitude>
                   <a:Landmark>Sheikh Mohammad Bin Zayed Rd</a:Landmark>
                   <a:Landmark_AR>شارع الشيخ محمد بن زايد</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Dubai Silicon Oasis</a:Area>
                   <a:AreaID>1076</a:AreaID>
                   <a:Area_AR>واحة دبي السيليكون</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:58:32</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:24</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>943</a:LocationID>
                   <a:Title>ENOC Petroleum Station</a:Title>
                   <a:Title_AR>محطة بترول إينوك</a:Title_AR>
                   <a:Address1>Al Safa St</a:Address1>
                   <a:Address1_AR>شارع الصفا</a:Address1_AR>
                   <a:Address2>Al Safa St</a:Address2>
                   <a:Address2_AR>شارع الصفا</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.211111</a:Latitude>
                   <a:Longitude>55.259722</a:Longitude>
                   <a:Landmark>Al Safa St</a:Landmark>
                   <a:Landmark_AR>شارع الصفا</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Bada'a</a:Area>
                   <a:AreaID>1128</a:AreaID>
                   <a:Area_AR>البدع</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:58:32</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:23</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>944</a:LocationID>
                   <a:Title>ENOC Petroleum Station</a:Title>
                   <a:Title_AR>محطة بترول إينوك</a:Title_AR>
                   <a:Address1>Al Ouds St</a:Address1>
                   <a:Address1_AR>شارع القدس</a:Address1_AR>
                   <a:Address2>Al Ouds St</a:Address2>
                   <a:Address2_AR>شارع القدس</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.258611</a:Latitude>
                   <a:Longitude>55.380556</a:Longitude>
                   <a:Landmark>Al Ouds St</a:Landmark>
                   <a:Landmark_AR>شارع القدس</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL TWAR 2</a:Area>
                   <a:AreaID>1077</a:AreaID>
                   <a:Area_AR>2 الطوار</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:58:32</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:23</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>945</a:LocationID>
                   <a:Title>ENOC Petroleum Station</a:Title>
                   <a:Title_AR>محطة بترول إينوك</a:Title_AR>
                   <a:Address1>Al Khail Rd</a:Address1>
                   <a:Address1_AR>شارع الخيل</a:Address1_AR>
                   <a:Address2>Al Khail Rd</a:Address2>
                   <a:Address2_AR>شارع الخيل</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.152778</a:Latitude>
                   <a:Longitude>55.260278</a:Longitude>
                   <a:Landmark>Al Khail Rd</a:Landmark>
                   <a:Landmark_AR>شارع الخيل</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL QUOZ 4</a:Area>
                   <a:AreaID>1123</a:AreaID>
                   <a:Area_AR>حي القوز 4</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:58:33</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:22</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>946</a:LocationID>
                   <a:Title>ENOC Petroleum Station</a:Title>
                   <a:Title_AR>محطة بترول إينوك</a:Title_AR>
                   <a:Address1>Al Wasl Rd</a:Address1>
                   <a:Address1_AR>شارع الوصل</a:Address1_AR>
                   <a:Address2>Al Wasl Rd</a:Address2>
                   <a:Address2_AR>شارع الوصل</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.132483</a:Latitude>
                   <a:Longitude>55.199157</a:Longitude>
                   <a:Landmark>Al Wasl Rd</a:Landmark>
                   <a:Landmark_AR>شارع الوصل</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>UM AL SHEIF</a:Area>
                   <a:AreaID>1078</a:AreaID>
                   <a:Area_AR>ام الشيف</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:58:33</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:23</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>947</a:LocationID>
                   <a:Title>ENOC Petroleum Station</a:Title>
                   <a:Title_AR>محطة بترول إينوك</a:Title_AR>
                   <a:Address1>Dubai Sharjah Rd</a:Address1>
                   <a:Address1_AR>شارع دبي الشارقة</a:Address1_AR>
                   <a:Address2>Dubai Sharjah Rd</a:Address2>
                   <a:Address2_AR>شارع دبي الشارقة</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.27153056</a:Latitude>
                   <a:Longitude>55.34440833</a:Longitude>
                   <a:Landmark>Dubai Sharjah Rd</a:Landmark>
                   <a:Landmark_AR>شارع دبي الشارقة</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Khabaisi - Dubai</a:Area>
                   <a:AreaID>1079</a:AreaID>
                   <a:Area_AR>الخبيصي - دبي</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:58:53</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:19</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>948</a:LocationID>
                   <a:Title>ENOC Petroleum Station</a:Title>
                   <a:Title_AR>محطة بترول إينوك</a:Title_AR>
                   <a:Address1>Al Barsha police station south</a:Address1>
                   <a:Address1_AR>مركز شرطة البرشا جنوب</a:Address1_AR>
                   <a:Address2>Al Barsha police station south</a:Address2>
                   <a:Address2_AR>مركز شرطة البرشا جنوب</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.08094722</a:Latitude>
                   <a:Longitude>55.21589722</a:Longitude>
                   <a:Landmark>Al Barsha police station south</a:Landmark>
                   <a:Landmark_AR>مركز شرطة البرشا جنوب</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Barsha South</a:Area>
                   <a:AreaID>1080</a:AreaID>
                   <a:Area_AR>جنوب البرشاء</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:14</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:18</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>949</a:LocationID>
                   <a:Title>ENOC Petroleum Station</a:Title>
                   <a:Title_AR>محطة بترول إينوك</a:Title_AR>
                   <a:Address1>Nadd Shamma Park</a:Address1>
                   <a:Address1_AR>حديقة ند شما</a:Address1_AR>
                   <a:Address2>Nadd Shamma Park</a:Address2>
                   <a:Address2_AR>حديقة ند شما</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.21534722</a:Latitude>
                   <a:Longitude>55.37991111</a:Longitude>
                   <a:Landmark>Nadd Shamma Park</a:Landmark>
                   <a:Landmark_AR>حديقة ند شما</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL RASHIDIYA</a:Area>
                   <a:AreaID>1081</a:AreaID>
                   <a:Area_AR>الراشدية</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:14</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:18</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>950</a:LocationID>
                   <a:Title>ENOC Petroleum Station</a:Title>
                   <a:Title_AR>محطة بترول إينوك</a:Title_AR>
                   <a:Address1>Clinical Pathology Services</a:Address1>
                   <a:Address1_AR>كلينيكال باثولوجي سيرفيسيز</a:Address1_AR>
                   <a:Address2>Clinical Pathology Services</a:Address2>
                   <a:Address2_AR>كلينيكال باثولوجي سيرفيسيز</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.106349</a:Latitude>
                   <a:Longitude>55.227882</a:Longitude>
                   <a:Landmark>Clinical Pathology Services</a:Landmark>
                   <a:Landmark_AR>كلينيكال باثولوجي سيرفيسيز</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL QUOZ INDUSTRIAL AREA 4</a:Area>
                   <a:AreaID>1082</a:AreaID>
                   <a:Area_AR>منطقة القوز الصناعية 4</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:14</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:18</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>951</a:LocationID>
                   <a:Title>ENOC Petroleum Station</a:Title>
                   <a:Title_AR>محطة بترول إينوك</a:Title_AR>
                   <a:Address1>Saudi German Hospital</a:Address1>
                   <a:Address1_AR>المستشفى السعودي الألماني</a:Address1_AR>
                   <a:Address2>Saudi German Hospital</a:Address2>
                   <a:Address2_AR>المستشفى السعودي الألماني</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.092486</a:Latitude>
                   <a:Longitude>55.186447</a:Longitude>
                   <a:Landmark>Saudi German Hospital</a:Landmark>
                   <a:Landmark_AR>المستشفى السعودي الألماني</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Barsha 3</a:Area>
                   <a:AreaID>1083</a:AreaID>
                   <a:Area_AR>البرشاء 3</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:15</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:17</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>952</a:LocationID>
                   <a:Title>EPPCO Petroleum Station</a:Title>
                   <a:Title_AR>محطة بترول إيبكو</a:Title_AR>
                   <a:Address1>Nadd Al Hamar Rd</a:Address1>
                   <a:Address1_AR>شارع ند الحمر</a:Address1_AR>
                   <a:Address2>Nadd Al Hamar Rd</a:Address2>
                   <a:Address2_AR>شارع ند الحمر</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.224167</a:Latitude>
                   <a:Longitude>55.376944</a:Longitude>
                   <a:Landmark>Nadd Al Hamar Rd</a:Landmark>
                   <a:Landmark_AR>شارع ند الحمر</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL RASHIDIYA</a:Area>
                   <a:AreaID>1081</a:AreaID>
                   <a:Area_AR>الراشدية</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:15</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:18</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>953</a:LocationID>
                   <a:Title>EPPCO Petroleum Station</a:Title>
                   <a:Title_AR>محطة بترول إيبكو</a:Title_AR>
                   <a:Address1>Tasjeel</a:Address1>
                   <a:Address1_AR>تسجيل</a:Address1_AR>
                   <a:Address2>Tasjeel</a:Address2>
                   <a:Address2_AR>تسجيل</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.174167</a:Latitude>
                   <a:Longitude>55.370833</a:Longitude>
                   <a:Landmark>Tasjeel</a:Landmark>
                   <a:Landmark_AR>تسجيل</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Ras Al Khor Industrial area</a:Area>
                   <a:AreaID>1073</a:AreaID>
                   <a:Area_AR>منطقة رأس الخور الصناعية</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:16</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:18</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>954</a:LocationID>
                   <a:Title>EPPCO Petroleum Station</a:Title>
                   <a:Title_AR>محطة بترول إيبكو</a:Title_AR>
                   <a:Address1>Abu Hail Health Center</a:Address1>
                   <a:Address1_AR>مركز ابوهيل الطبي</a:Address1_AR>
                   <a:Address2>Abu Hail Health Center</a:Address2>
                   <a:Address2_AR>مركز ابوهيل الطبي</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.28191389</a:Latitude>
                   <a:Longitude>55.33519167</a:Longitude>
                   <a:Landmark>Abu Hail Health Center</a:Landmark>
                   <a:Landmark_AR>مركز ابوهيل الطبي</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Hor Al Anz</a:Area>
                   <a:AreaID>1084</a:AreaID>
                   <a:Area_AR>هور العنز</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:16</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:17</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>955</a:LocationID>
                   <a:Title>Al Aweer Used Cars Complex</a:Title>
                   <a:Title_AR>العوير سوق السيارات المستعملة</a:Title_AR>
                   <a:Address1>Emirates Trading Company</a:Address1>
                   <a:Address1_AR>شركة الإمارات للتجارة</a:Address1_AR>
                   <a:Address2>Emirates Trading Company</a:Address2>
                   <a:Address2_AR>شركة الإمارات للتجارة</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.17195278</a:Latitude>
                   <a:Longitude>55.36854444</a:Longitude>
                   <a:Landmark>Emirates Trading Company</a:Landmark>
                   <a:Landmark_AR>شركة الإمارات للتجارة</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Ras Al Khor Industrial area</a:Area>
                   <a:AreaID>1073</a:AreaID>
                   <a:Area_AR>منطقة رأس الخور الصناعية</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:17</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:16</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>956</a:LocationID>
                   <a:Title>European Business Center</a:Title>
                   <a:Title_AR>المركز الأوروبي للأعمال</a:Title_AR>
                   <a:Address1>The Green Community</a:Address1>
                   <a:Address1_AR>قرية المجتمع الخضراء</a:Address1_AR>
                   <a:Address2>The Green Community</a:Address2>
                   <a:Address2_AR>قرية المجتمع الخضراء</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.00429167</a:Latitude>
                   <a:Longitude>55.15490833</a:Longitude>
                   <a:Landmark>The Green Community</a:Landmark>
                   <a:Landmark_AR>قرية المجتمع الخضراء</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>DUBAI INVESTMENTS PARK</a:Area>
                   <a:AreaID>1053</a:AreaID>
                   <a:Area_AR>مجمع دبي للإستثمار</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:17</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:17</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>957</a:LocationID>
                   <a:Title>Families Supermarket</a:Title>
                   <a:Title_AR>سوبرماركت العائلات</a:Title_AR>
                   <a:Address1>Bin Saqer Mosque</a:Address1>
                   <a:Address1_AR>مسجد بن صقر</a:Address1_AR>
                   <a:Address2>Bin Saqer Mosque</a:Address2>
                   <a:Address2_AR>مسجد بن صقر</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.27432778</a:Latitude>
                   <a:Longitude>55.30448889</a:Longitude>
                   <a:Landmark>Bin Saqer Mosque</a:Landmark>
                   <a:Landmark_AR>مسجد بن صقر</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Naif</a:Area>
                   <a:AreaID>1127</a:AreaID>
                   <a:Area_AR>نايف</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:18</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:13</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>958</a:LocationID>
                   <a:Title>GEANT Supermarket</a:Title>
                   <a:Title_AR>جيانت سوبرماركت</a:Title_AR>
                   <a:Address1>Cluster Q</a:Address1>
                   <a:Address1_AR>التجمع  Q</a:Address1_AR>
                   <a:Address2>Cluster Q</a:Address2>
                   <a:Address2_AR>التجمع  Q</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.076407</a:Latitude>
                   <a:Longitude>55.146032</a:Longitude>
                   <a:Landmark>Cluster Q</a:Landmark>
                   <a:Landmark_AR>التجمع  Q</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Jumeirah Lakes Towers</a:Area>
                   <a:AreaID>1085</a:AreaID>
                   <a:Area_AR>أبراج بحيرات الجميرا</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:18</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:12</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>959</a:LocationID>
                   <a:Title>Grand City Mall</a:Title>
                   <a:Title_AR>جراند سيتي مول</a:Title_AR>
                   <a:Address1>Al Quoz Industrial Area 3 Bus Terminal</a:Address1>
                   <a:Address1_AR>محطة باصات القوز الصناعية 3</a:Address1_AR>
                   <a:Address2>Al Quoz Industrial Area 3 Bus Terminal</a:Address2>
                   <a:Address2_AR>محطة باصات القوز الصناعية 3</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.128611</a:Latitude>
                   <a:Longitude>55.2325</a:Longitude>
                   <a:Landmark>Al Quoz Industrial Area 3 Bus Terminal</a:Landmark>
                   <a:Landmark_AR>محطة باصات القوز الصناعية 3</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL QUOZ INDUSTRIAL AREA 4</a:Area>
                   <a:AreaID>1082</a:AreaID>
                   <a:Area_AR>منطقة القوز الصناعية 4</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:18</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:12</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>960</a:LocationID>
                   <a:Title>Grand Express</a:Title>
                   <a:Title_AR>غراند إكسبرس</a:Title_AR>
                   <a:Address1>Nuzul community center</a:Address1>
                   <a:Address1_AR>نزل كوميونيتي سنتر</a:Address1_AR>
                   <a:Address2>Nuzul community center</a:Address2>
                   <a:Address2_AR>نزل كوميونيتي سنتر</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.001293</a:Latitude>
                   <a:Longitude>55.104294</a:Longitude>
                   <a:Landmark>Nuzul community center</a:Landmark>
                   <a:Landmark_AR>نزل كوميونيتي سنتر</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>JEBEL ALI INDUSTRIAL AREA</a:Area>
                   <a:AreaID>1126</a:AreaID>
                   <a:Area_AR>جبل علي منطقة صناعية</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:19</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:11</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>961</a:LocationID>
                   <a:Title>Grand Shopping Mall</a:Title>
                   <a:Title_AR>جراند شوبنغ مول</a:Title_AR>
                   <a:Address1>Al Khail Mall</a:Address1>
                   <a:Address1_AR>الخيل مول</a:Address1_AR>
                   <a:Address2>Al Khail Mall</a:Address2>
                   <a:Address2_AR>الخيل مول</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.147778</a:Latitude>
                   <a:Longitude>55.245833</a:Longitude>
                   <a:Landmark>Al Khail Mall</a:Landmark>
                   <a:Landmark_AR>الخيل مول</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL QUOZ INDUSTRIAL AREA 1</a:Area>
                   <a:AreaID>1086</a:AreaID>
                   <a:Area_AR>منطقة القوز الصناعية 1</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:19</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:11</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>962</a:LocationID>
                   <a:Title>Hadeqat al Madina Hyper Market</a:Title>
                   <a:Title_AR>هايبرماركت حديقة المدينة</a:Title_AR>
                   <a:Address1>UAE Exchange center</a:Address1>
                   <a:Address1_AR>مركز الإمارات للصرافة</a:Address1_AR>
                   <a:Address2>UAE Exchange center</a:Address2>
                   <a:Address2_AR>مركز الإمارات للصرافة</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.980573</a:Latitude>
                   <a:Longitude>55.156487</a:Longitude>
                   <a:Landmark>UAE Exchange center</a:Landmark>
                   <a:Landmark_AR>مركز الإمارات للصرافة</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>DUBAI INVESTMENTS PARK</a:Area>
                   <a:AreaID>1053</a:AreaID>
                   <a:Area_AR>مجمع دبي للإستثمار</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:19</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:12</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>963</a:LocationID>
                   <a:Title>Jmart Supermarket</a:Title>
                   <a:Title_AR>جي مارت سوبرماركت</a:Title_AR>
                   <a:Address1>Al Quoz Park 3</a:Address1>
                   <a:Address1_AR>حديقة القوز 3</a:Address1_AR>
                   <a:Address2>Al Quoz Park 3</a:Address2>
                   <a:Address2_AR>حديقة القوز 3</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.167652</a:Latitude>
                   <a:Longitude>55.249257</a:Longitude>
                   <a:Landmark>Al Quoz Park 3</a:Landmark>
                   <a:Landmark_AR>حديقة القوز 3</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL QUOZ 1</a:Area>
                   <a:AreaID>1087</a:AreaID>
                   <a:Area_AR>القوز 1</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:20</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:10</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>964</a:LocationID>
                   <a:Title>Jmart Supermarket</a:Title>
                   <a:Title_AR>جي مارت سوبرماركت</a:Title_AR>
                   <a:Address1>Eid Mussalla Al Muteena</a:Address1>
                   <a:Address1_AR>مصلى العيد في المطينة</a:Address1_AR>
                   <a:Address2>Eid Mussalla Al Muteena</a:Address2>
                   <a:Address2_AR>مصلى العيد في المطينة</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.277537</a:Latitude>
                   <a:Longitude>55.322292</a:Longitude>
                   <a:Landmark>Eid Mussalla Al Muteena</a:Landmark>
                   <a:Landmark_AR>مصلى العيد في المطينة</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Muteena</a:Area>
                   <a:AreaID>1088</a:AreaID>
                   <a:Area_AR>المطينة</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:20</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:11</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>965</a:LocationID>
                   <a:Title>Lulu Hypermarket</a:Title>
                   <a:Title_AR>لولو هايبرماركت</a:Title_AR>
                   <a:Address1>Dubai American Academy</a:Address1>
                   <a:Address1_AR>اكاديمية دبي الامريكية</a:Address1_AR>
                   <a:Address2>Dubai American Academy</a:Address2>
                   <a:Address2_AR>اكاديمية دبي الامريكية</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.116667</a:Latitude>
                   <a:Longitude>55.2075</a:Longitude>
                   <a:Landmark>Dubai American Academy</a:Landmark>
                   <a:Landmark_AR>اكاديمية دبي الامريكية</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Barsha 1</a:Area>
                   <a:AreaID>1125</a:AreaID>
                   <a:Area_AR>البرشاء 1</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:20</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:12</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>966</a:LocationID>
                   <a:Title>Lulu Hypermarket</a:Title>
                   <a:Title_AR>لولو هايبرماركت</a:Title_AR>
                   <a:Address1>Sheikh Rashid Rd</a:Address1>
                   <a:Address1_AR>شارع الشيخ راشد</a:Address1_AR>
                   <a:Address2>Sheikh Rashid Rd</a:Address2>
                   <a:Address2_AR>شارع الشيخ راشد</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.238611</a:Latitude>
                   <a:Longitude>55.299722</a:Longitude>
                   <a:Landmark>Sheikh Rashid Rd</a:Landmark>
                   <a:Landmark_AR>شارع الشيخ راشد</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Karama</a:Area>
                   <a:AreaID>1132</a:AreaID>
                   <a:Area_AR>الكرامة</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:21</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:10</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>967</a:LocationID>
                   <a:Title>Lulu Hypermarket</a:Title>
                   <a:Title_AR>لولو هايبرماركت</a:Title_AR>
                   <a:Address1>Al Ahli Stadium Metro Station</a:Address1>
                   <a:Address1_AR>محطة مترواستاد الأهلي</a:Address1_AR>
                   <a:Address2>Al Ahli Stadium Metro Station</a:Address2>
                   <a:Address2_AR>محطة مترواستاد الأهلي</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.278889</a:Latitude>
                   <a:Longitude>55.362222</a:Longitude>
                   <a:Landmark>Al Ahli Stadium Metro Station</a:Landmark>
                   <a:Landmark_AR>محطة مترواستاد الأهلي</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Qusais 1</a:Area>
                   <a:AreaID>1119</a:AreaID>
                   <a:Area_AR>القصيص 1</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:22</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:07</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>968</a:LocationID>
                   <a:Title>Lulu Village</a:Title>
                   <a:Title_AR>قرية اللولو</a:Title_AR>
                   <a:Address1>Abdul Rehman Al Kateet Mosque</a:Address1>
                   <a:Address1_AR>مسجد عبدالرحمان الخطيط</a:Address1_AR>
                   <a:Address2>Abdul Rehman Al Kateet Mosque</a:Address2>
                   <a:Address2_AR>مسجد عبدالرحمان الخطيط</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.280833</a:Latitude>
                   <a:Longitude>55.410556</a:Longitude>
                   <a:Landmark>Abdul Rehman Al Kateet Mosque</a:Landmark>
                   <a:Landmark_AR>مسجد عبدالرحمان الخطيط</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>MUHAISNAH 4</a:Area>
                   <a:AreaID>1089</a:AreaID>
                   <a:Area_AR>محيصنة 4</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:22</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:06</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>969</a:LocationID>
                   <a:Title>Mall Of Emirates</a:Title>
                   <a:Title_AR>مول الإمارات</a:Title_AR>
                   <a:Address1>Ski Dubai</a:Address1>
                   <a:Address1_AR>سكي دبي</a:Address1_AR>
                   <a:Address2>Ski Dubai</a:Address2>
                   <a:Address2_AR>سكي دبي</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.117778</a:Latitude>
                   <a:Longitude>55.200278</a:Longitude>
                   <a:Landmark>Ski Dubai</a:Landmark>
                   <a:Landmark_AR>سكي دبي</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Barsha 1</a:Area>
                   <a:AreaID>1125</a:AreaID>
                   <a:Area_AR>البرشاء 1</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:22</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:06</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>970</a:LocationID>
                   <a:Title>Nesto Hypermarket</a:Title>
                   <a:Title_AR>نستو هايبرماركت</a:Title_AR>
                   <a:Address1>Fatima Shopping Center</a:Address1>
                   <a:Address1_AR>مركز فاطمة للتسوق</a:Address1_AR>
                   <a:Address2>Fatima Shopping Center</a:Address2>
                   <a:Address2_AR>مركز فاطمة للتسوق</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.006705</a:Latitude>
                   <a:Longitude>55.106972</a:Longitude>
                   <a:Landmark>Fatima Shopping Center</a:Landmark>
                   <a:Landmark_AR>مركز فاطمة للتسوق</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>JEBEL ALI INDUSTRIAL AREA</a:Area>
                   <a:AreaID>1126</a:AreaID>
                   <a:Area_AR>جبل علي منطقة صناعية</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:23</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:05</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>971</a:LocationID>
                   <a:Title>NMC Speciality Hospital</a:Title>
                   <a:Title_AR>مستشفى المركز الطبي الجديد التخصصي</a:Title_AR>
                   <a:Address1>Beit Al Khair Society</a:Address1>
                   <a:Address1_AR>جمعية بيت الخير</a:Address1_AR>
                   <a:Address2>Beit Al Khair Society</a:Address2>
                   <a:Address2_AR>جمعية بيت الخير</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.289722</a:Latitude>
                   <a:Longitude>55.369167</a:Longitude>
                   <a:Landmark>Beit Al Khair Society</a:Landmark>
                   <a:Landmark_AR>جمعية بيت الخير</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL NAHDA 2</a:Area>
                   <a:AreaID>1090</a:AreaID>
                   <a:Area_AR>النهدة 2</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:23</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:06</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>972</a:LocationID>
                   <a:Title>Super Bonanza Hypermarket</a:Title>
                   <a:Title_AR>سوبر بونانزا هايبرماركت</a:Title_AR>
                   <a:Address1>Al Khaleej Metal coat</a:Address1>
                   <a:Address1_AR>الخليج لطلاء المعادن</a:Address1_AR>
                   <a:Address2>Al Khaleej Metal coat</a:Address2>
                   <a:Address2_AR>الخليج لطلاء المعادن</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.132119</a:Latitude>
                   <a:Longitude>55.246535</a:Longitude>
                   <a:Landmark>Al Khaleej Metal coat</a:Landmark>
                   <a:Landmark_AR>الخليج لطلاء المعادن</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL QUOZ INDUSTRIAL AREA 2</a:Area>
                   <a:AreaID>1051</a:AreaID>
                   <a:Area_AR>منطقة القوز الصناعية 2</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:24</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:04</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>973</a:LocationID>
                   <a:Title>Reef Mall</a:Title>
                   <a:Title_AR>الريف مول</a:Title_AR>
                   <a:Address1>Ansar Gallery</a:Address1>
                   <a:Address1_AR>انصار جاليري</a:Address1_AR>
                   <a:Address2>Ansar Gallery</a:Address2>
                   <a:Address2_AR>انصار جاليري</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.269167</a:Latitude>
                   <a:Longitude>55.323056</a:Longitude>
                   <a:Landmark>Ansar Gallery</a:Landmark>
                   <a:Landmark_AR>انصار جاليري</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL MURAQQABAT</a:Area>
                   <a:AreaID>1121</a:AreaID>
                   <a:Area_AR>المرقبات</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:24</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:05</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>974</a:LocationID>
                   <a:Title>Silver Star electronics</a:Title>
                   <a:Title_AR>الكترونيات النجم الفضي</a:Title_AR>
                   <a:Address1>Satwa Bus Station</a:Address1>
                   <a:Address1_AR>محطة باصات السطوة</a:Address1_AR>
                   <a:Address2>Satwa Bus Station</a:Address2>
                   <a:Address2_AR>محطة باصات السطوة</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.227281</a:Latitude>
                   <a:Longitude>55.274316</a:Longitude>
                   <a:Landmark>Satwa Bus Station</a:Landmark>
                   <a:Landmark_AR>محطة باصات السطوة</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Satwa</a:Area>
                   <a:AreaID>1091</a:AreaID>
                   <a:Area_AR>السطوة</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:24</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:06</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>975</a:LocationID>
                   <a:Title>United Hyper Market</a:Title>
                   <a:Title_AR>يونايتد هايبر ماركت</a:Title_AR>
                   <a:Address1>Muraqabat Police station</a:Address1>
                   <a:Address1_AR>مركز شرطة المرقبات</a:Address1_AR>
                   <a:Address2>Muraqabat Police station</a:Address2>
                   <a:Address2_AR>مركز شرطة المرقبات</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.27254722</a:Latitude>
                   <a:Longitude>55.330325</a:Longitude>
                   <a:Landmark>Muraqabat Police station</a:Landmark>
                   <a:Landmark_AR>مركز شرطة المرقبات</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Hor Al Anz</a:Area>
                   <a:AreaID>1084</a:AreaID>
                   <a:Area_AR>هور العنز</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:25</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:01</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>976</a:LocationID>
                   <a:Title>Union Cooperative Society</a:Title>
                   <a:Title_AR>جمعية الإتحاد التعاونية</a:Title_AR>
                   <a:Address1>GEMS wellington primary school</a:Address1>
                   <a:Address1_AR>مدرسة جيمس ويلينغتون الابتدائية</a:Address1_AR>
                   <a:Address2>GEMS wellington primary school</a:Address2>
                   <a:Address2_AR>مدرسة جيمس ويلينغتون الابتدائية</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.21039444</a:Latitude>
                   <a:Longitude>55.27078333</a:Longitude>
                   <a:Landmark>GEMS wellington primary school</a:Landmark>
                   <a:Landmark_AR>مدرسة جيمس ويلينغتون الابتدائية</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Satwa</a:Area>
                   <a:AreaID>1091</a:AreaID>
                   <a:Area_AR>السطوة</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:25</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:05</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>977</a:LocationID>
                   <a:Title>Union Cooperative Society</a:Title>
                   <a:Title_AR>جمعية الإتحاد التعاونية</a:Title_AR>
                   <a:Address1>Al Rashidiya Post Office</a:Address1>
                   <a:Address1_AR>مكتب بريد الراشدية</a:Address1_AR>
                   <a:Address2>Al Rashidiya Post Office</a:Address2>
                   <a:Address2_AR>مكتب بريد الراشدية</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.228056</a:Latitude>
                   <a:Longitude>55.383889</a:Longitude>
                   <a:Landmark>Al Rashidiya Post Office</a:Landmark>
                   <a:Landmark_AR>مكتب بريد الراشدية</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL RASHIDIYA</a:Area>
                   <a:AreaID>1081</a:AreaID>
                   <a:Area_AR>الراشدية</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:25</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:04</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>978</a:LocationID>
                   <a:Title>Union Cooperative Society</a:Title>
                   <a:Title_AR>جمعية الإتحاد التعاونية</a:Title_AR>
                   <a:Address1>Al Ittihad Secondary School</a:Address1>
                   <a:Address1_AR>مدرسة الإتحاد</a:Address1_AR>
                   <a:Address2>Al Ittihad Secondary School</a:Address2>
                   <a:Address2_AR>مدرسة الإتحاد</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.283419</a:Latitude>
                   <a:Longitude>55.34089</a:Longitude>
                   <a:Landmark>Al Ittihad Secondary School</a:Landmark>
                   <a:Landmark_AR>مدرسة الإتحاد</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Wahida</a:Area>
                   <a:AreaID>1092</a:AreaID>
                   <a:Area_AR>الوحيدة</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:26</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:01</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>979</a:LocationID>
                   <a:Title>Union Cooperative Society</a:Title>
                   <a:Title_AR>جمعية الاتحاد التعاونية</a:Title_AR>
                   <a:Address1>Karam Metro Station</a:Address1>
                   <a:Address1_AR>محطة مترو الكرامة</a:Address1_AR>
                   <a:Address2>Karam Metro Station</a:Address2>
                   <a:Address2_AR>محطة مترو الكرامة</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.242426</a:Latitude>
                   <a:Longitude>55.296385</a:Longitude>
                   <a:Landmark>Karam Metro Station</a:Landmark>
                   <a:Landmark_AR>محطة مترو الكرامة</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL MANKHOOL</a:Area>
                   <a:AreaID>1093</a:AreaID>
                   <a:Area_AR>المنخول</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:26</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:00</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>980</a:LocationID>
                   <a:Title>Union Cooperative Society</a:Title>
                   <a:Title_AR>جمعية الاتحاد التعاونية</a:Title_AR>
                   <a:Address1>Al Tawar 2 Park</a:Address1>
                   <a:Address1_AR>حديقة الطوار 2</a:Address1_AR>
                   <a:Address2>Al Tawar 2 Park</a:Address2>
                   <a:Address2_AR>حديقة الطوار 2</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.27047778</a:Latitude>
                   <a:Longitude>55.37169722</a:Longitude>
                   <a:Landmark>Al Tawar 2 Park</a:Landmark>
                   <a:Landmark_AR>حديقة الطوار 2</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Twar 1</a:Area>
                   <a:AreaID>1063</a:AreaID>
                   <a:Area_AR>الطوار 1</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:26</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:00</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>981</a:LocationID>
                   <a:Title>Zulekha Hospital</a:Title>
                   <a:Title_AR>مستشفى زليخة</a:Title_AR>
                   <a:Address1>Al Nahda Pond Park</a:Address1>
                   <a:Address1_AR>حديقة بحيرة النهدة</a:Address1_AR>
                   <a:Address2>Al Nahda Pond Park</a:Address2>
                   <a:Address2_AR>حديقة بحيرة النهدة</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.291111</a:Latitude>
                   <a:Longitude>55.383889</a:Longitude>
                   <a:Landmark>Al Nahda Pond Park</a:Landmark>
                   <a:Landmark_AR>حديقة بحيرة النهدة</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL NAHDA 2</a:Area>
                   <a:AreaID>1090</a:AreaID>
                   <a:Area_AR>النهدة 2</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:27</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:59</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>982</a:LocationID>
                   <a:Title>Salam Al Madeena Supermarket</a:Title>
                   <a:Title_AR>سلام المدينة سوبرماركت</a:Title_AR>
                   <a:Address1>jebel Ali Industrial area 1</a:Address1>
                   <a:Address1_AR>جبل علي الصناعية 1</a:Address1_AR>
                   <a:Address2>jebel Ali Industrial area 1</a:Address2>
                   <a:Address2_AR>جبل علي الصناعية 1</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.002244</a:Latitude>
                   <a:Longitude>55.108629</a:Longitude>
                   <a:Landmark>jebel Ali Industrial area 1</a:Landmark>
                   <a:Landmark_AR>جبل علي الصناعية 1</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>JEBEL ALI INDUSTRIAL AREA</a:Area>
                   <a:AreaID>1126</a:AreaID>
                   <a:Area_AR>جبل علي منطقة صناعية</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:28</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:59</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>983</a:LocationID>
                   <a:Title>Carrefour</a:Title>
                   <a:Title_AR>كارفور</a:Title_AR>
                   <a:Address1>Al Wasel vita shopping plaza</a:Address1>
                   <a:Address1_AR>الوصل فيتا شوبينغ بلازا</a:Address1_AR>
                   <a:Address2>Al Wasel vita shopping plaza</a:Address2>
                   <a:Address2_AR>الوصل فيتا شوبينغ بلازا</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.20944</a:Latitude>
                   <a:Longitude>55.255003</a:Longitude>
                   <a:Landmark>Al Wasel vita shopping plaza</a:Landmark>
                   <a:Landmark_AR>الوصل فيتا شوبينغ بلازا</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>JUMEIRA</a:Area>
                   <a:AreaID>1094</a:AreaID>
                   <a:Area_AR>جميرا</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:27</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:21:00</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>984</a:LocationID>
                   <a:Title>Drive up ATM Nad Al Hamar</a:Title>
                   <a:Title_AR>الصراف الآلي المخصص لخدمة السيارات في ند الحمر</a:Title_AR>
                   <a:Address1>Emarat Petroluem station</a:Address1>
                   <a:Address1_AR>محطة بترول الإمارات</a:Address1_AR>
                   <a:Address2>Emarat Petroluem station</a:Address2>
                   <a:Address2_AR>محطة بترول الإمارات</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.201775</a:Latitude>
                   <a:Longitude>55.376511</a:Longitude>
                   <a:Landmark>Emarat Petroluem station</a:Landmark>
                   <a:Landmark_AR>محطة بترول الإمارات</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Nad Al Hamar</a:Area>
                   <a:AreaID>1050</a:AreaID>
                   <a:Area_AR>ند الحمر</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:28</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:59</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>985</a:LocationID>
                   <a:Title>Express Al Madeena Supermarket</a:Title>
                   <a:Title_AR>سوبرماركت إكسبرس المدينة</a:Title_AR>
                   <a:Address1>Emirates Post Office</a:Address1>
                   <a:Address1_AR>مكتب بريد الإمارات</a:Address1_AR>
                   <a:Address2>Emirates Post Office</a:Address2>
                   <a:Address2_AR>مكتب بريد الإمارات</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.257893</a:Latitude>
                   <a:Longitude>55.424015</a:Longitude>
                   <a:Landmark>Emirates Post Office</a:Landmark>
                   <a:Landmark_AR>مكتب بريد الإمارات</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Muhaisnah</a:Area>
                   <a:AreaID>1052</a:AreaID>
                   <a:Area_AR>محيصنه</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:28</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:59</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>986</a:LocationID>
                   <a:Title>Mango Supermarket</a:Title>
                   <a:Title_AR>سوبرماركت مانغو</a:Title_AR>
                   <a:Address1>Abu Dhar Al Ghifari Masjid</a:Address1>
                   <a:Address1_AR>مسجد أبو ذر الغفاري</a:Address1_AR>
                   <a:Address2>Abu Dhar Al Ghifari Masjid</a:Address2>
                   <a:Address2_AR>مسجد أبو ذر الغفاري</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.273703</a:Latitude>
                   <a:Longitude>55.428029</a:Longitude>
                   <a:Landmark>Abu Dhar Al Ghifari Masjid</a:Landmark>
                   <a:Landmark_AR>مسجد أبو ذر الغفاري</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Muhaisnah</a:Area>
                   <a:AreaID>1052</a:AreaID>
                   <a:Area_AR>محيصنه</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:29</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:54</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>987</a:LocationID>
                   <a:Title>Emirates Secretarial Center</a:Title>
                   <a:Title_AR>مركز الإمارات لخدمات رجال الأعمال</a:Title_AR>
                   <a:Address1>General Post Office</a:Address1>
                   <a:Address1_AR>مكتب البريد المركزي</a:Address1_AR>
                   <a:Address2>General Post Office</a:Address2>
                   <a:Address2_AR>مكتب البريد المركزي</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.24533611</a:Latitude>
                   <a:Longitude>55.30974167</a:Longitude>
                   <a:Landmark>General Post Office</a:Landmark>
                   <a:Landmark_AR>مكتب البريد المركزي</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Karama</a:Area>
                   <a:AreaID>1132</a:AreaID>
                   <a:Area_AR>الكرامة</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:29</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:55</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>988</a:LocationID>
                   <a:Title>Azhr Al Madina Supermarket</a:Title>
                   <a:Title_AR>أزهر المدينة سوبرماركت</a:Title_AR>
                   <a:Address1>Grand City mall</a:Address1>
                   <a:Address1_AR>غراند سيتي مول</a:Address1_AR>
                   <a:Address2>Grand City mall</a:Address2>
                   <a:Address2_AR>غراند سيتي مول</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.126901</a:Latitude>
                   <a:Longitude>55.236064</a:Longitude>
                   <a:Landmark>Grand City mall</a:Landmark>
                   <a:Landmark_AR>غراند سيتي مول</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL QUOZ INDUSTRIAL AREA 4</a:Area>
                   <a:AreaID>1082</a:AreaID>
                   <a:Area_AR>منطقة القوز الصناعية 4</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:29</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:59</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>989</a:LocationID>
                   <a:Title>Al Madina Hypermarket Sonapur</a:Title>
                   <a:Title_AR>المدينة هايبرماركت</a:Title_AR>
                   <a:Address1>Qusais bus station</a:Address1>
                   <a:Address1_AR>محطة باصات القصيص</a:Address1_AR>
                   <a:Address2>Qusais bus station</a:Address2>
                   <a:Address2_AR>محطة باصات القصيص</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.265539</a:Latitude>
                   <a:Longitude>55.433173</a:Longitude>
                   <a:Landmark>Qusais bus station</a:Landmark>
                   <a:Landmark_AR>محطة باصات القصيص</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Muhaisnah</a:Area>
                   <a:AreaID>1052</a:AreaID>
                   <a:Area_AR>محيصنه</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:30</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:54</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>990</a:LocationID>
                   <a:Title>Al Maya Super Market</a:Title>
                   <a:Title_AR>المايا سوبر ماركت</a:Title_AR>
                   <a:Address1>Silicon Gate 1 Tower</a:Address1>
                   <a:Address1_AR>برج بوابة السيليكون واحد</a:Address1_AR>
                   <a:Address2>Silicon Gate 1 Tower</a:Address2>
                   <a:Address2_AR>برج بوابة السيليكون واحد</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.117287</a:Latitude>
                   <a:Longitude>55.391076</a:Longitude>
                   <a:Landmark>Silicon Gate 1 Tower</a:Landmark>
                   <a:Landmark_AR>برج بوابة السيليكون واحد</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Dubai Silicon Oasis</a:Area>
                   <a:AreaID>1076</a:AreaID>
                   <a:Area_AR>واحة دبي السيليكون</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:30</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:55</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>991</a:LocationID>
                   <a:Title>Aswaaq Super Market</a:Title>
                   <a:Title_AR>أسواق سوبر ماركت</a:Title_AR>
                   <a:Address1>ENOC Petrol Station</a:Address1>
                   <a:Address1_AR>محطة إنوك للبترول</a:Address1_AR>
                   <a:Address2>ENOC Petrol Station</a:Address2>
                   <a:Address2_AR>محطة إنوك للبترول</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.250048</a:Latitude>
                   <a:Longitude>55.453908</a:Longitude>
                   <a:Landmark>ENOC Petrol Station</a:Landmark>
                   <a:Landmark_AR>محطة إنوك للبترول</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>Al Mizhar</a:Area>
                   <a:AreaID>1133</a:AreaID>
                   <a:Area_AR>المزهر</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:30</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>6</a:ServiceID>
                         <a:Title>Johara</a:Title>
                         <a:Title_AR>جوهرة</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:54</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>992</a:LocationID>
                   <a:Title>Union Cooperative Society</a:Title>
                   <a:Title_AR>جمعية الإتحاد التعاونية</a:Title_AR>
                   <a:Address1>Al Awir vegetables &amp; fruits market</a:Address1>
                   <a:Address1_AR>سوق الخضار و الفواكه العوير</a:Address1_AR>
                   <a:Address2>Al Awir vegetables &amp; fruits market</a:Address2>
                   <a:Address2_AR>سوق الخضار و الفواكه العوير</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.175556</a:Latitude>
                   <a:Longitude>55.386667</a:Longitude>
                   <a:Landmark>Al Awir vegetables &amp; fruits market</a:Landmark>
                   <a:Landmark_AR>سوق الخضار و الفواكه العوير</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Ras Al Khor Industrial area</a:Area>
                   <a:AreaID>1073</a:AreaID>
                   <a:Area_AR>منطقة رأس الخور الصناعية</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:31</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>6</a:ServiceID>
                         <a:Title>Johara</a:Title>
                         <a:Title_AR>جوهرة</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:54</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>993</a:LocationID>
                   <a:Title>Dubai World Trade Center</a:Title>
                   <a:Title_AR>مركز دبي التجاري العالمي</a:Title_AR>
                   <a:Address1>Emirates towers</a:Address1>
                   <a:Address1_AR>أبراج الإمارات</a:Address1_AR>
                   <a:Address2>Emirates towers</a:Address2>
                   <a:Address2_AR>أبراج الإمارات</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.2229</a:Latitude>
                   <a:Longitude>55.288233</a:Longitude>
                   <a:Landmark>Emirates towers</a:Landmark>
                   <a:Landmark_AR>أبراج الإمارات</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Trade Centre</a:Area>
                   <a:AreaID>1095</a:AreaID>
                   <a:Area_AR>المركز التجاري</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:31</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:53</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>994</a:LocationID>
                   <a:Title>Mr.Fresh Muteena</a:Title>
                   <a:Title_AR>مستر فريش هايبرماركت</a:Title_AR>
                   <a:Address1>Sheraton Deira</a:Address1>
                   <a:Address1_AR>شيراتون ديرة</a:Address1_AR>
                   <a:Address2>Sheraton Deira</a:Address2>
                   <a:Address2_AR>شيراتون ديرة</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.274634</a:Latitude>
                   <a:Longitude>55.326606</a:Longitude>
                   <a:Landmark>Sheraton Deira</a:Landmark>
                   <a:Landmark_AR>شيراتون ديرة</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Muteena</a:Area>
                   <a:AreaID>1088</a:AreaID>
                   <a:Area_AR>المطينة</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:31</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:53</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>995</a:LocationID>
                   <a:Title>Union Cooperative Society</a:Title>
                   <a:Title_AR>جمعية الإتحاد التعاونية</a:Title_AR>
                   <a:Address1>Al Safa Park</a:Address1>
                   <a:Address1_AR>حديقة الصفا</a:Address1_AR>
                   <a:Address2>Al Safa Park</a:Address2>
                   <a:Address2_AR>حديقة الصفا</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.1875</a:Latitude>
                   <a:Longitude>55.238889</a:Longitude>
                   <a:Landmark>Al Safa Park</a:Landmark>
                   <a:Landmark_AR>حديقة الصفا</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>JUMEIRA</a:Area>
                   <a:AreaID>1094</a:AreaID>
                   <a:Area_AR>جميرا</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:32</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:48</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>996</a:LocationID>
                   <a:Title>Fida Al Madina Hypermarket</a:Title>
                   <a:Title_AR>فدا المدينة هايبرماركت</a:Title_AR>
                   <a:Address1>Premier</a:Address1>
                   <a:Address1_AR>بريمير</a:Address1_AR>
                   <a:Address2>Premier</a:Address2>
                   <a:Address2_AR>بريمير</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.985037</a:Latitude>
                   <a:Longitude>55.195986</a:Longitude>
                   <a:Landmark>Premier</a:Landmark>
                   <a:Landmark_AR>بريمير</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Dubai Investment Park 2</a:Area>
                   <a:AreaID>1116</a:AreaID>
                   <a:Area_AR>مجمع دبي للاستثمار 2</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:32</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:52</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>997</a:LocationID>
                   <a:Title>Marhaba Mall</a:Title>
                   <a:Title_AR>مرحبا مول</a:Title_AR>
                   <a:Address1>Al Samari Residence</a:Address1>
                   <a:Address1_AR>مساكن السماري</a:Address1_AR>
                   <a:Address2>Al Samari Residence</a:Address2>
                   <a:Address2_AR>مساكن السماري</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.182512</a:Latitude>
                   <a:Longitude>55.377361</a:Longitude>
                   <a:Landmark>Al Samari Residence</a:Landmark>
                   <a:Landmark_AR>مساكن السماري</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Ras Al Khor Industrial area</a:Area>
                   <a:AreaID>1073</a:AreaID>
                   <a:Area_AR>منطقة رأس الخور الصناعية</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:32</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:53</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>998</a:LocationID>
                   <a:Title>Carrefour Sports City</a:Title>
                   <a:Title_AR>كارفور سبورتس سيتي</a:Title_AR>
                   <a:Address1>The Matrix Building</a:Address1>
                   <a:Address1_AR>برج ماتريكس</a:Address1_AR>
                   <a:Address2>The Matrix Building</a:Address2>
                   <a:Address2_AR>برج ماتريكس</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.039425</a:Latitude>
                   <a:Longitude>55.220637</a:Longitude>
                   <a:Landmark>The Matrix Building</a:Landmark>
                   <a:Landmark_AR>برج ماتريكس</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Dubai Sports City</a:Area>
                   <a:AreaID>1117</a:AreaID>
                   <a:Area_AR>دبي سبورتس سيتي</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:33</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:48</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>999</a:LocationID>
                   <a:Title>Dubai Airport T1 Concourse D Ground level</a:Title>
                   <a:Title_AR>مطار دبي الدولي  المبنى 1 كونكورس D الطابق الأرضي</a:Title_AR>
                   <a:Address1>Terminal 1</a:Address1>
                   <a:Address1_AR>المبنى رقم 1</a:Address1_AR>
                   <a:Address2>Terminal 1</a:Address2>
                   <a:Address2_AR>المبنى رقم 1</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.248693</a:Latitude>
                   <a:Longitude>55.352694</a:Longitude>
                   <a:Landmark>Terminal 1</a:Landmark>
                   <a:Landmark_AR>المبنى رقم 1</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Dubai International Airport</a:Area>
                   <a:AreaID>1060</a:AreaID>
                   <a:Area_AR>مطار دبي الدولي</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:33</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:47</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1000</a:LocationID>
                   <a:Title>Dubai Airport T1 Concourse D Mezzanine floor</a:Title>
                   <a:Title_AR>مطار دبي الدولي  المبنى 1 كونكورس D طابق الميزانين</a:Title_AR>
                   <a:Address1>Terminal 1</a:Address1>
                   <a:Address1_AR>المبنى رقم 1</a:Address1_AR>
                   <a:Address2>Terminal 1</a:Address2>
                   <a:Address2_AR>المبنى رقم 1</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.248693</a:Latitude>
                   <a:Longitude>55.352694</a:Longitude>
                   <a:Landmark>Terminal 1</a:Landmark>
                   <a:Landmark_AR>المبنى رقم 1</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Dubai International Airport</a:Area>
                   <a:AreaID>1060</a:AreaID>
                   <a:Area_AR>مطار دبي الدولي</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:33</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:47</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1001</a:LocationID>
                   <a:Title>Choithram Supermarket Jumeirah  Village Circle</a:Title>
                   <a:Title_AR>شويترام سوبرماركت قرية جميرا الدائرية</a:Title_AR>
                   <a:Address1>Manhattan towers</a:Address1>
                   <a:Address1_AR>أبراج مانهاتن</a:Address1_AR>
                   <a:Address2>Manhattan towers</a:Address2>
                   <a:Address2_AR>أبراج مانهاتن</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.068958</a:Latitude>
                   <a:Longitude>55.207522</a:Longitude>
                   <a:Landmark>Manhattan towers</a:Landmark>
                   <a:Landmark_AR>أبراج مانهاتن</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Jumeirah  Village Circle</a:Area>
                   <a:AreaID>1118</a:AreaID>
                   <a:Area_AR>قرية جميرا الدائرية</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T17:59:34</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:47</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1002</a:LocationID>
                   <a:Title>Souq Extra Al Qouz</a:Title>
                   <a:Title_AR>سوق إكسترا القوز</a:Title_AR>
                   <a:Address1>Galadari Motor Driving Centre</a:Address1>
                   <a:Address1_AR>مركز كلداري لتعليم قيادة السيارات</a:Address1_AR>
                   <a:Address2>Galadari Motor Driving Centre</a:Address2>
                   <a:Address2_AR>مركز كلداري لتعليم قيادة السيارات</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.174074</a:Latitude>
                   <a:Longitude>55.250479</a:Longitude>
                   <a:Landmark>Galadari Motor Driving Centre</a:Landmark>
                   <a:Landmark_AR>مركز كلداري لتعليم قيادة السيارات</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL QUOZ 1</a:Area>
                   <a:AreaID>1087</a:AreaID>
                   <a:Area_AR>القوز 1</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:00:05</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:46</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1003</a:LocationID>
                   <a:Title>Main Branch</a:Title>
                   <a:Title_AR>الفرع الرئيسي</a:Title_AR>
                   <a:Address1>Deira City Center metro station</a:Address1>
                   <a:Address1_AR>محطة ميترو ديرة سيتي سنتر</a:Address1_AR>
                   <a:Address2>Deira City Center metro station</a:Address2>
                   <a:Address2_AR>محطة ميترو ديرة سيتي سنتر</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.255556</a:Latitude>
                   <a:Longitude>55.330833</a:Longitude>
                   <a:Landmark>Deira City Center metro station</a:Landmark>
                   <a:Landmark_AR>محطة ميترو ديرة سيتي سنتر</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>Port Saeed</a:Area>
                   <a:AreaID>1056</a:AreaID>
                   <a:Area_AR>بورت سعيد</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:00:05</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>6</a:ServiceID>
                         <a:Title>Johara</a:Title>
                         <a:Title_AR>جوهرة</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2018-08-07T15:13:28</a:updateTimeStamp>
                   <a:BranchID>001</a:BranchID>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1004</a:LocationID>
                   <a:Title>Al Souq Branch</a:Title>
                   <a:Title_AR>فرع السوق</a:Title_AR>
                   <a:Address1>Deira Twin Towers</a:Address1>
                   <a:Address1_AR>الأبراج التوأم ديرة</a:Address1_AR>
                   <a:Address2>Deira Twin Towers</a:Address2>
                   <a:Address2_AR>الأبراج التوأم ديرة</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.265918</a:Latitude>
                   <a:Longitude>55.309082</a:Longitude>
                   <a:Landmark>Deira Twin Towers</a:Landmark>
                   <a:Landmark_AR>الأبراج التوأم ديرة</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>AL RIGGA</a:Area>
                   <a:AreaID>1096</a:AreaID>
                   <a:Area_AR>الرقة</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:00:06</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:46</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1005</a:LocationID>
                   <a:Title>Shaikh Zayed Rd. Branch</a:Title>
                   <a:Title_AR>فرع شارع الشيخ زايد</a:Title_AR>
                   <a:Address1>Shangrila hotel</a:Address1>
                   <a:Address1_AR>فندرق شنغريلا</a:Address1_AR>
                   <a:Address2>Shangrila hotel</a:Address2>
                   <a:Address2_AR>فندرق شنغريلا</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.209444</a:Latitude>
                   <a:Longitude>55.273056</a:Longitude>
                   <a:Landmark>Shangrila hotel</a:Landmark>
                   <a:Landmark_AR>فندرق شنغريلا</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>Sheikh Zayed Road</a:Area>
                   <a:AreaID>1097</a:AreaID>
                   <a:Area_AR>شارع الشيخ زايد</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:00:06</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:47</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1006</a:LocationID>
                   <a:Title>Bur Dubai Branch</a:Title>
                   <a:Title_AR>فرع بر دبي</a:Title_AR>
                   <a:Address1>Pakstani Consulate</a:Address1>
                   <a:Address1_AR>القنصلية الباكستانية</a:Address1_AR>
                   <a:Address2>Pakstani Consulate</a:Address2>
                   <a:Address2_AR>القنصلية الباكستانية</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.254271</a:Latitude>
                   <a:Longitude>55.305965</a:Longitude>
                   <a:Landmark>Pakstani Consulate</a:Landmark>
                   <a:Landmark_AR>القنصلية الباكستانية</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>UMM HURAIR</a:Area>
                   <a:AreaID>1098</a:AreaID>
                   <a:Area_AR>أم هرير</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:00:07</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>6</a:ServiceID>
                         <a:Title>Johara</a:Title>
                         <a:Title_AR>جوهرة</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:40</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1007</a:LocationID>
                   <a:Title>Jumeirah Ladies Branch</a:Title>
                   <a:Title_AR>فرع الجميرا للسيدات</a:Title_AR>
                   <a:Address1>Dubai Zoo</a:Address1>
                   <a:Address1_AR>حديقة حيوانات في دبي</a:Address1_AR>
                   <a:Address2>Dubai Zoo</a:Address2>
                   <a:Address2_AR>حديقة حيوانات في دبي</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.220497</a:Latitude>
                   <a:Longitude>55.254352</a:Longitude>
                   <a:Landmark>Dubai Zoo</a:Landmark>
                   <a:Landmark_AR>حديقة حيوانات في دبي</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>JUMEIRA</a:Area>
                   <a:AreaID>1094</a:AreaID>
                   <a:Area_AR>جميرا</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:00:07</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:40</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1008</a:LocationID>
                   <a:Title>Dubai Internet City Branch</a:Title>
                   <a:Title_AR>فرع مدينة دبي للإنترنت</a:Title_AR>
                   <a:Address1>Radisson Blu hotel</a:Address1>
                   <a:Address1_AR>فندق راديسون بلو</a:Address1_AR>
                   <a:Address2>Radisson Blu hotel</a:Address2>
                   <a:Address2_AR>فندق راديسون بلو</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.094167</a:Latitude>
                   <a:Longitude>55.157222</a:Longitude>
                   <a:Landmark>Radisson Blu hotel</a:Landmark>
                   <a:Landmark_AR>فندق راديسون بلو</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>DUBAI INTERNET CITY</a:Area>
                   <a:AreaID>1099</a:AreaID>
                   <a:Area_AR>مدينة دبي للإنترنت</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:00:07</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>6</a:ServiceID>
                         <a:Title>Johara</a:Title>
                         <a:Title_AR>جوهرة</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:46</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1009</a:LocationID>
                   <a:Title>Al Twar Branch</a:Title>
                   <a:Title_AR>فرع الطوار</a:Title_AR>
                   <a:Address1>Federal Electriciy &amp; Water Authority</a:Address1>
                   <a:Address1_AR>الهيئة الاتحادية للكهرباء و الماء</a:Address1_AR>
                   <a:Address2>Federal Electriciy &amp; Water Authority</a:Address2>
                   <a:Address2_AR>الهيئة الاتحادية للكهرباء و الماء</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.266667</a:Latitude>
                   <a:Longitude>55.381111</a:Longitude>
                   <a:Landmark>Federal Electriciy &amp; Water Authority</a:Landmark>
                   <a:Landmark_AR>الهيئة الاتحادية للكهرباء و الماء</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>Al Qusais 2</a:Area>
                   <a:AreaID>1100</a:AreaID>
                   <a:Area_AR>القصيص 2</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:00:08</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:40</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1010</a:LocationID>
                   <a:Title>Al Dhiyafah Road Branch</a:Title>
                   <a:Title_AR>فرع شارع الضيافة</a:Title_AR>
                   <a:Address1>DUNE Centre</a:Address1>
                   <a:Address1_AR>دون سنتر</a:Address1_AR>
                   <a:Address2>DUNE Centre</a:Address2>
                   <a:Address2_AR>دون سنتر</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.237387</a:Latitude>
                   <a:Longitude>55.275881</a:Longitude>
                   <a:Landmark>DUNE Centre</a:Landmark>
                   <a:Landmark_AR>دون سنتر</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>Al Hudaiba</a:Area>
                   <a:AreaID>1101</a:AreaID>
                   <a:Area_AR>الحضيبة</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:00:08</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:41</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1011</a:LocationID>
                   <a:Title>Ras Al Khor Branch</a:Title>
                   <a:Title_AR>فرع رأس الخور</a:Title_AR>
                   <a:Address1>Tamam Vehicle Testing and Registration Services</a:Address1>
                   <a:Address1_AR>تمام لخدمة فحص و تسجيل السيارات</a:Address1_AR>
                   <a:Address2>Tamam Vehicle Testing and Registration Services</a:Address2>
                   <a:Address2_AR>تمام لخدمة فحص و تسجيل السيارات</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.185051</a:Latitude>
                   <a:Longitude>55.350348</a:Longitude>
                   <a:Landmark>Tamam Vehicle Testing and Registration Services</a:Landmark>
                   <a:Landmark_AR>تمام لخدمة فحص و تسجيل السيارات</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>Ras Al Khor Industrial area</a:Area>
                   <a:AreaID>1073</a:AreaID>
                   <a:Area_AR>منطقة رأس الخور الصناعية</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:00:09</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:40</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1012</a:LocationID>
                   <a:Title>Salah Eldin Road Branch</a:Title>
                   <a:Title_AR>فرع شارع صلاح الدين</a:Title_AR>
                   <a:Address1>Reef Mall</a:Address1>
                   <a:Address1_AR>الريف مول</a:Address1_AR>
                   <a:Address2>Reef Mall</a:Address2>
                   <a:Address2_AR>الريف مول</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.270058</a:Latitude>
                   <a:Longitude>55.325031</a:Longitude>
                   <a:Landmark>Reef Mall</a:Landmark>
                   <a:Landmark_AR>الريف مول</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>AL MURAQQABAT</a:Area>
                   <a:AreaID>1121</a:AreaID>
                   <a:Area_AR>المرقبات</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:00:09</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>6</a:ServiceID>
                         <a:Title>Johara</a:Title>
                         <a:Title_AR>جوهرة</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:39</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1013</a:LocationID>
                   <a:Title>Umm Suqaim Branch</a:Title>
                   <a:Title_AR>فرع أم سقيم</a:Title_AR>
                   <a:Address1>ENOC Petrol Station</a:Address1>
                   <a:Address1_AR>محطة إنوك للبترول</a:Address1_AR>
                   <a:Address2>ENOC Petrol Station</a:Address2>
                   <a:Address2_AR>محطة إنوك للبترول</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.169431</a:Latitude>
                   <a:Longitude>55.215884</a:Longitude>
                   <a:Landmark>ENOC Petrol Station</a:Landmark>
                   <a:Landmark_AR>محطة إنوك للبترول</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>UMM SUQEIM</a:Area>
                   <a:AreaID>1075</a:AreaID>
                   <a:Area_AR>أم سقيم</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:00:09</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:39</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1014</a:LocationID>
                   <a:Title>Ibn Battuta Mall Branch</a:Title>
                   <a:Title_AR>فرع ابن بطوطة مول</a:Title_AR>
                   <a:Address1>Ibn Batutto Mall</a:Address1>
                   <a:Address1_AR>ابن بطوطة مول</a:Address1_AR>
                   <a:Address2>Ibn Batutto Mall</a:Address2>
                   <a:Address2_AR>ابن بطوطة مول</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.045176</a:Latitude>
                   <a:Longitude>55.11995</a:Longitude>
                   <a:Landmark>Ibn Batutto Mall</a:Landmark>
                   <a:Landmark_AR>ابن بطوطة مول</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 10AM – 10PM</a:Timings>
                   <a:Area>JEBEL ALI VILLAGE</a:Area>
                   <a:AreaID>1068</a:AreaID>
                   <a:Area_AR>قرية جبل علي</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 10 صباحاً الى 10 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:00:10</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:39</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1015</a:LocationID>
                   <a:Title>Al Itthad Branch</a:Title>
                   <a:Title_AR>فرع شارع الإتحاد</a:Title_AR>
                   <a:Address1>ENOC Petrol Station</a:Address1>
                   <a:Address1_AR>محطة بترول إينوك</a:Address1_AR>
                   <a:Address2>ENOC Petrol Station</a:Address2>
                   <a:Address2_AR>محطة بترول إينوك</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.270878</a:Latitude>
                   <a:Longitude>55.343628</a:Longitude>
                   <a:Landmark>ENOC Petrol Station</a:Landmark>
                   <a:Landmark_AR>محطة بترول إينوك</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Khabaisi - Dubai</a:Area>
                   <a:AreaID>1079</a:AreaID>
                   <a:Area_AR>الخبيصي - دبي</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:00:36</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:36</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1016</a:LocationID>
                   <a:Title>Abu Hail Ladies Branch</a:Title>
                   <a:Title_AR>فرع أبو هيل للسيدات</a:Title_AR>
                   <a:Address1>Branch closed</a:Address1>
                   <a:Address1_AR>وزارة الشباب و الرياضة</a:Address1_AR>
                   <a:Address2/>
                   <a:Address2_AR>وزارة الشباب و الرياضة</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.279444</a:Latitude>
                   <a:Longitude>55.343333</a:Longitude>
                   <a:Landmark>visit Mamzar branch</a:Landmark>
                   <a:Landmark_AR>وزارة الشباب و الرياضة</a:Landmark_AR>
                   <a:Timings/>
                   <a:Area>Hor Al Anz</a:Area>
                   <a:AreaID>1084</a:AreaID>
                   <a:Area_AR>هور العنز</a:Area_AR>
                   <a:Timings_AR/>
                   <a:creationTimeStamp>2016-10-19T18:00:36</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2017-06-28T13:03:02</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1017</a:LocationID>
                   <a:Title>Oud Meitha Branch</a:Title>
                   <a:Title_AR>فرع عود ميثاء</a:Title_AR>
                   <a:Address1>American Hospital</a:Address1>
                   <a:Address1_AR>المستشفى الأمريكي</a:Address1_AR>
                   <a:Address2>American Hospital</a:Address2>
                   <a:Address2_AR>المستشفى الأمريكي</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.233889</a:Latitude>
                   <a:Longitude>55.312222</a:Longitude>
                   <a:Landmark>American Hospital</a:Landmark>
                   <a:Landmark_AR>المستشفى الأمريكي</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>OUD METHA</a:Area>
                   <a:AreaID>1102</a:AreaID>
                   <a:Area_AR>عود ميثاء</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:00:36</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:38</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1018</a:LocationID>
                   <a:Title>JBR Branch</a:Title>
                   <a:Title_AR>فرع جميرا بيتش ريزيدنس</a:Title_AR>
                   <a:Address1>Hilton Dubai The Walk</a:Address1>
                   <a:Address1_AR>فندق هيلتون دبي ذا ووك</a:Address1_AR>
                   <a:Address2>Hilton Dubai The Walk</a:Address2>
                   <a:Address2_AR>فندق هيلتون دبي ذا ووك</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.078154</a:Latitude>
                   <a:Longitude>55.134868</a:Longitude>
                   <a:Landmark>Hilton Dubai The Walk</a:Landmark>
                   <a:Landmark_AR>فندق هيلتون دبي ذا ووك</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 10AM – 4 PM</a:Timings>
                   <a:Area>Jumeira Beach Residence</a:Area>
                   <a:AreaID>1103</a:AreaID>
                   <a:Area_AR>جميرا بيتش ريزيدنس</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 10 صباحاً الى 4 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:00:37</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:35</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1019</a:LocationID>
                   <a:Title>Dubai Silicon Oasis Branch</a:Title>
                   <a:Title_AR>فرع واحة دبي للسيليكون</a:Title_AR>
                   <a:Address1>Silicon Oasis Headquarter</a:Address1>
                   <a:Address1_AR>المكتب الرئيسي لواحة السيليكون</a:Address1_AR>
                   <a:Address2>Silicon Oasis Headquarter</a:Address2>
                   <a:Address2_AR>المكتب الرئيسي لواحة السيليكون</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.12475278</a:Latitude>
                   <a:Longitude>55.38061667</a:Longitude>
                   <a:Landmark>Silicon Oasis Headquarter</a:Landmark>
                   <a:Landmark_AR>المكتب الرئيسي لواحة السيليكون</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 4 PM</a:Timings>
                   <a:Area>Dubai Silicon Oasis</a:Area>
                   <a:AreaID>1076</a:AreaID>
                   <a:Area_AR>واحة دبي السيليكون</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 4 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:00:37</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>6</a:ServiceID>
                         <a:Title>Johara</a:Title>
                         <a:Title_AR>جوهرة</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:34</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1020</a:LocationID>
                   <a:Title>Nad Al Hamar Branch / Ladies Branch</a:Title>
                   <a:Title_AR>فرع ند الحمر</a:Title_AR>
                   <a:Address1>Belrmaithah Club</a:Address1>
                   <a:Address1_AR>نادي بالرميثه</a:Address1_AR>
                   <a:Address2>Belrmaithah Club</a:Address2>
                   <a:Address2_AR>نادي بالرميثه</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.214167</a:Latitude>
                   <a:Longitude>55.379167</a:Longitude>
                   <a:Landmark>Belrmaithah Club</a:Landmark>
                   <a:Landmark_AR>نادي بالرميثه</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>Nad Al Hamar</a:Area>
                   <a:AreaID>1050</a:AreaID>
                   <a:Area_AR>ند الحمر</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:00:37</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:35</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1021</a:LocationID>
                   <a:Title>Emaar Business Park Branch</a:Title>
                   <a:Title_AR>فرع إعمار بزنس بارك</a:Title_AR>
                   <a:Address1>Sahiba Tower</a:Address1>
                   <a:Address1_AR>برج الشيبة</a:Address1_AR>
                   <a:Address2>Sahiba Tower</a:Address2>
                   <a:Address2_AR>برج الشيبة</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.097085</a:Latitude>
                   <a:Longitude>55.170741</a:Longitude>
                   <a:Landmark>Sahiba Tower</a:Landmark>
                   <a:Landmark_AR>برج الشيبة</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>TECOM</a:Area>
                   <a:AreaID>1104</a:AreaID>
                   <a:Area_AR>تيكوم</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:00:38</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:34</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1022</a:LocationID>
                   <a:Title>International City Branch</a:Title>
                   <a:Title_AR>فرع المدينة العالمية</a:Title_AR>
                   <a:Address1>Royal Residences</a:Address1>
                   <a:Address1_AR>رويال ريزيدنس</a:Address1_AR>
                   <a:Address2>Royal Residences</a:Address2>
                   <a:Address2_AR>رويال ريزيدنس</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.166384</a:Latitude>
                   <a:Longitude>55.409838</a:Longitude>
                   <a:Landmark>Royal Residences</a:Landmark>
                   <a:Landmark_AR>رويال ريزيدنس</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>International City</a:Area>
                   <a:AreaID>1105</a:AreaID>
                   <a:Area_AR>المدينة العالمية</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-
    19T18:00:38</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:33</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1023</a:LocationID>
                   <a:Title>Al Nahda Branch</a:Title>
                   <a:Title_AR>فرع النهدة</a:Title_AR>
                   <a:Address1>ENOC Petrol Station</a:Address1>
                   <a:Address1_AR>محطة إنوك للبترول</a:Address1_AR>
                   <a:Address2>ENOC Petrol Station</a:Address2>
                   <a:Address2_AR>محطة إنوك للبترول</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.29529</a:Latitude>
                   <a:Longitude>55.372224</a:Longitude>
                   <a:Landmark>ENOC Petrol Station</a:Landmark>
                   <a:Landmark_AR>محطة إنوك للبترول</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>AL NAHDA 1</a:Area>
                   <a:AreaID>1106</a:AreaID>
                   <a:Area_AR>النهدة 1</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:00:38</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:33</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1024</a:LocationID>
                   <a:Title>Mirdif City Center Branch</a:Title>
                   <a:Title_AR>فرع مردف سيتي سنتر</a:Title_AR>
                   <a:Address1>Mirdif City Center</a:Address1>
                   <a:Address1_AR>مردف سيتي سنتر</a:Address1_AR>
                   <a:Address2>Mirdif City Center</a:Address2>
                   <a:Address2_AR>مردف سيتي سنتر</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.21611111</a:Latitude>
                   <a:Longitude>55.4075</a:Longitude>
                   <a:Landmark>Mirdif City Center</a:Landmark>
                   <a:Landmark_AR>مردف سيتي سنتر</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 10AM – 10PM</a:Timings>
                   <a:Area>Mirdif</a:Area>
                   <a:AreaID>1107</a:AreaID>
                   <a:Area_AR>مردف</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 10 صباحاً الى 10 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:00:39</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:27</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1025</a:LocationID>
                   <a:Title>Al Qusais Branch</a:Title>
                   <a:Title_AR>فرع القصيص</a:Title_AR>
                   <a:Address1>EPPCO Petrol station</a:Address1>
                   <a:Address1_AR>محطة إيبكو للبترول</a:Address1_AR>
                   <a:Address2>EPPCO Petrol station</a:Address2>
                   <a:Address2_AR>محطة إيبكو للبترول</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.295954</a:Latitude>
                   <a:Longitude>55.39666667</a:Longitude>
                   <a:Landmark>EPPCO Petrol station</a:Landmark>
                   <a:Landmark_AR>محطة إيبكو للبترول</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>Al Qusais Industrial Area 4</a:Area>
                   <a:AreaID>1108</a:AreaID>
                   <a:Area_AR>القصيص منطقة صناعية 4</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:00:39</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:33</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1026</a:LocationID>
                   <a:Title>Al Lisaili Branch</a:Title>
                   <a:Title_AR>فرع الليسيللي</a:Title_AR>
                   <a:Address1>Al Lisaili market</a:Address1>
                   <a:Address1_AR>سوق الليسيلي</a:Address1_AR>
                   <a:Address2>Al Lisaili market</a:Address2>
                   <a:Address2_AR>سوق الليسيلي</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.95111111</a:Latitude>
                   <a:Longitude>55.50833333</a:Longitude>
                   <a:Landmark>Al Lisaili market</a:Landmark>
                   <a:Landmark_AR>سوق الليسيلي</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>Al Lisaili</a:Area>
                   <a:AreaID>1109</a:AreaID>
                   <a:Area_AR>الليسيلي</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:00:39</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:32</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1027</a:LocationID>
                   <a:Title>Muhaisnah Al Ittihad Mall Branch</a:Title>
                   <a:Title_AR>فرع المحيصنة الاتحاد مول</a:Title_AR>
                   <a:Address1>Etihad Mall</a:Address1>
                   <a:Address1_AR>الاتحاد مول</a:Address1_AR>
                   <a:Address2>Etihad Mall</a:Address2>
                   <a:Address2_AR>الاتحاد مول</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.237139</a:Latitude>
                   <a:Longitude>55.420333</a:Longitude>
                   <a:Landmark>Etihad Mall</a:Landmark>
                   <a:Landmark_AR>الاتحاد مول</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 10AM – 10PM</a:Timings>
                   <a:Area>MUHAISNAH 1</a:Area>
                   <a:AreaID>1110</a:AreaID>
                   <a:Area_AR>محيصنة 1</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 10 صباحاً الى 10 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:00:39</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>6</a:ServiceID>
                         <a:Title>Johara</a:Title>
                         <a:Title_AR>جوهرة</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:32</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1028</a:LocationID>
                   <a:Title>Al Mamzar Branch / Ladies Branch</a:Title>
                   <a:Title_AR>فرع الممزر</a:Title_AR>
                   <a:Address1>Dubai Public Library</a:Address1>
                   <a:Address1_AR>مكتبة دبي العامة</a:Address1_AR>
                   <a:Address2>Dubai Public Library</a:Address2>
                   <a:Address2_AR>مكتبة دبي العامة</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.285667</a:Latitude>
                   <a:Longitude>55.351222</a:Longitude>
                   <a:Landmark>Dubai Public Library</a:Landmark>
                   <a:Landmark_AR>مكتبة دبي العامة</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>HOR AL ANZ EAST</a:Area>
                   <a:AreaID>1111</a:AreaID>
                   <a:Area_AR>جنوب هور العنز</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:00:55</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:27</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1029</a:LocationID>
                   <a:Title>Al Maktoom Road Branch "Exclusively for Al Islami Private Banking Customers"</a:Title>
                   <a:Title_AR>شارع المكتوم "حصرياً لمتعاملي الإسلامي للخدمات المصرفية الخاصة"</a:Title_AR>
                   <a:Address1>Clock tower round about</a:Address1>
                   <a:Address1_AR>دوار الساعه</a:Address1_AR>
                   <a:Address2>Clock tower round about</a:Address2>
                   <a:Address2_AR>دوار الساعه</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.257611</a:Latitude>
                   <a:Longitude>55.328861</a:Longitude>
                   <a:Landmark>Clock tower round about</a:Landmark>
                   <a:Landmark_AR>دوار الساعه</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>Port Saeed</a:Area>
                   <a:AreaID>1056</a:AreaID>
                   <a:Area_AR>بورت سعيد</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:00:56</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:26</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1030</a:LocationID>
                   <a:Title>Dubai Mall Branch</a:Title>
                   <a:Title_AR>فرع دبي مول</a:Title_AR>
                   <a:Address1>Dubai Mall</a:Address1>
                   <a:Address1_AR>دبي مول</a:Address1_AR>
                   <a:Address2>Dubai Mall</a:Address2>
                   <a:Address2_AR>دبي مول</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.19777778</a:Latitude>
                   <a:Longitude>55.28</a:Longitude>
                   <a:Landmark>Dubai Mall</a:Landmark>
                   <a:Landmark_AR>دبي مول</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 10AM – 10PM</a:Timings>
                   <a:Area>Down Town Dubai</a:Area>
                   <a:AreaID>1062</a:AreaID>
                   <a:Area_AR>وسط مدينة دبي</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 10 صباحاً الى 10 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:00:56</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2018-08-07T15:13:27</a:updateTimeStamp>
                   <a:BranchID>068</a:BranchID>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1031</a:LocationID>
                   <a:Title>Al Fahidi Branch</a:Title>
                   <a:Title_AR>فرع الفهيدي</a:Title_AR>
                   <a:Address1>Dubai Old Souq</a:Address1>
                   <a:Address1_AR>سوق دبي القديم</a:Address1_AR>
                   <a:Address2>Dubai Old Souq</a:Address2>
                   <a:Address2_AR>سوق دبي القديم</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.263524</a:Latitude>
                   <a:Longitude>55.293786</a:Longitude>
                   <a:Landmark>Dubai Old Souq</a:Landmark>
                   <a:Landmark_AR>سوق دبي القديم</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>Bur Dubai AL SOUQE AL KABEER</a:Area>
                   <a:AreaID>1059</a:AreaID>
                   <a:Area_AR>بر دبي السوق الكبير</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:00:56</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:28</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1032</a:LocationID>
                   <a:Title>Dubai International Airport Terminal 3 Branch</a:Title>
                   <a:Title_AR>فرع مطار دبي الدولي ـ المبنى 3</a:Title_AR>
                   <a:Address1>Dubai International Airport Terminal 3</a:Address1>
                   <a:Address1_AR>مطار دبي - المبنى رقم 3</a:Address1_AR>
                   <a:Address2>Dubai International Airport Terminal 3</a:Address2>
                   <a:Address2_AR>مطار دبي - المبنى رقم 3</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.250425</a:Latitude>
                   <a:Longitude>55.35777778</a:Longitude>
                   <a:Landmark>Dubai International Airport Terminal 3</a:Landmark>
                   <a:Landmark_AR>مطار دبي - المبنى رقم 3</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Dubai International Airport</a:Area>
                   <a:AreaID>1060</a:AreaID>
                   <a:Area_AR>مطار دبي الدولي</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:00:57</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:26</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1033</a:LocationID>
                   <a:Title>Al Karama Branch</a:Title>
                   <a:Title_AR>فرع الكرامة</a:Title_AR>
                   <a:Address1>Karama Shopping Center</a:Address1>
                   <a:Address1_AR>مركز الكرامة للتسوق</a:Address1_AR>
                   <a:Address2>Karama Shopping Center</a:Address2>
                   <a:Address2_AR>مركز الكرامة للتسوق</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.236282</a:Latitude>
                   <a:Longitude>55.30284</a:Longitude>
                   <a:Landmark>Karama Shopping Center</a:Landmark>
                   <a:Landmark_AR>مركز الكرامة للتسوق</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>Al Karama</a:Area>
                   <a:AreaID>1132</a:AreaID>
                   <a:Area_AR>الكرامة</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:00:57</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:27</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1034</a:LocationID>
                   <a:Title>Al Baraha Branch</a:Title>
                   <a:Title_AR>فرع البراحة</a:Title_AR>
                   <a:Address1>Belhoul Speciality Hospital</a:Address1>
                   <a:Address1_AR>مستشفى بلهول التخصصي</a:Address1_AR>
                   <a:Address2>Belhoul Speciality Hospital</a:Address2>
                   <a:Address2_AR>مستشفى بلهول التخصصي</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.28083333</a:Latitude>
                   <a:Longitude>55.31333333</a:Longitude>
                   <a:Landmark>Belhoul Speciality Hospital</a:Landmark>
                   <a:Landmark_AR>مستشفى بلهول التخصصي</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>Al Baraha</a:Area>
                   <a:AreaID>1112</a:AreaID>
                   <a:Area_AR>البراحة</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:00:57</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:26</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1035</a:LocationID>
                   <a:Title>Mall Of Emirates</a:Title>
                   <a:Title_AR>فرع  مول الإمارات</a:Title_AR>
                   <a:Address1>Mall of the Emirates</a:Address1>
                   <a:Address1_AR>مول الإمارات</a:Address1_AR>
                   <a:Address2>Mall of the Emirates</a:Address2>
                   <a:Address2_AR>مول الإمارات</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.117778</a:Latitude>
                   <a:Longitude>55.200278</a:Longitude>
                   <a:Landmark>Mall of the Emirates</a:Landmark>
                   <a:Landmark_AR>مول الإمارات</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 10AM – 4 PM</a:Timings>
                   <a:Area>Al Barsha 1</a:Area>
                   <a:AreaID>1125</a:AreaID>
                   <a:Area_AR>البرشاء 1</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 10 صباحاً الى 4 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:00:58</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:19</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1036</a:LocationID>
                   <a:Title>Al Barsha – Al Ittihad Mall Branch</a:Title>
                   <a:Title_AR>فرع البرشاء – الاتحاد مول</a:Title_AR>
                   <a:Address1>Al Barsha Hospital</a:Address1>
                   <a:Address1_AR>مستفى البرشا</a:Address1_AR>
                   <a:Address2>Al Barsha Hospital</a:Address2>
                   <a:Address2_AR>مستفى البرشا</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.09900278</a:Latitude>
                   <a:Longitude>55.20489167</a:Longitude>
                   <a:Landmark>Al Barsha Hospital</a:Landmark>
                   <a:Landmark_AR>مستفى البرشا</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 10AM – 10PM</a:Timings>
                   <a:Area>Al Barsha 2</a:Area>
                   <a:AreaID>1113</a:AreaID>
                   <a:Area_AR>البرشاء 2</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 10 صباحاً الى 10 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:00:58</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:26</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1037</a:LocationID>
                   <a:Title>Emirates Headquarters Branch</a:Title>
                   <a:Title_AR>فرع مبنى طيران الإمارات</a:Title_AR>
                   <a:Address1>Premier Inn Dubai Airport Hotel</a:Address1>
                   <a:Address1_AR>فندق بريميير إن مطار دبي</a:Address1_AR>
                   <a:Address2>Premier Inn Dubai Airport Hotel</a:Address2>
                   <a:Address2_AR>فندق بريميير إن مطار دبي</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.24138889</a:Latitude>
                   <a:Longitude>55.36611111</a:Longitude>
                   <a:Landmark>Premier Inn Dubai Airport Hotel</a:Landmark>
                   <a:Landmark_AR>فندق بريميير إن مطار دبي</a:Landmark_AR>
                   <a:Timings>Sunday to Thursday: 8 AM – 4 PM</a:Timings>
                   <a:Area>Garhoud</a:Area>
                   <a:AreaID>1055</a:AreaID>
                   <a:Area_AR>القرهود</a:Area_AR>
                   <a:Timings_AR>من الأحد إلى الخميس: 8 صباحاً الى 4 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:00:58</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:25</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1038</a:LocationID>
                   <a:Title>Gold Souq Branch</a:Title>
                   <a:Title_AR>فرع سوق الذهب</a:Title_AR>
                   <a:Address1>Fish market</a:Address1>
                   <a:Address1_AR>سوق السمك</a:Address1_AR>
                   <a:Address2>Fish market</a:Address2>
                   <a:Address2_AR>سوق السمك</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.271936</a:Latitude>
                   <a:Longitude>55.299747</a:Longitude>
                   <a:Landmark>Fish market</a:Landmark>
                   <a:Landmark_AR>سوق السمك</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>Al Sabkha</a:Area>
                   <a:AreaID>1058</a:AreaID>
                   <a:Area_AR>السبخة</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:00:59</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:20</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1039</a:LocationID>
                   <a:Title>Hatta Branch</a:Title>
                   <a:Title_AR>فرع حتّا</a:Title_AR>
                   <a:Address1>Hatta Round about</a:Address1>
                   <a:Address1_AR>دوّار حتّا</a:Address1_AR>
                   <a:Address2>Hatta Round about</a:Address2>
                   <a:Address2_AR>دوّار حتّا</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.81666667</a:Latitude>
                   <a:Longitude>56.13361111</a:Longitude>
                   <a:Landmark>Hatta Round about</a:Landmark>
                   <a:Landmark_AR>دوّار حتّا</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>Hatta</a:Area>
                   <a:AreaID>1114</a:AreaID>
                   <a:Area_AR>حتا</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:00:59</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:19</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1040</a:LocationID>
                   <a:Title>Business bay branch</a:Title>
                   <a:Title_AR>فرع الخليج التجاري</a:Title_AR>
                   <a:Address1>Burlington tower</a:Address1>
                   <a:Address1_AR>برج برلينغتون</a:Address1_AR>
                   <a:Address2>Burlington tower</a:Address2>
                   <a:Address2_AR>برج برلينغتون</a:Address2_AR>
                   <a:EmiratesID>4</a:EmiratesID>
                   <a:Emirates>Dubai</a:Emirates>
                   <a:Emirates_AR>دبي</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.184794</a:Latitude>
                   <a:Longitude>55.264575</a:Longitude>
                   <a:Landmark>Burlington tower</a:Landmark>
                   <a:Landmark_AR>برج برلينغتون</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>Business bay</a:Area>
                   <a:AreaID>1115</a:AreaID>
                   <a:Area_AR>الخليج التجاري</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:01:00</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:19</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1041</a:LocationID>
                   <a:Title>EGP Humaid Petroleum station</a:Title>
                   <a:Title_AR>EGP محطة وقود حميد</a:Title_AR>
                   <a:Address1>IMBA Trading</a:Address1>
                   <a:Address1_AR>IMBA للتجارة</a:Address1_AR>
                   <a:Address2>IMBA Trading</a:Address2>
                   <a:Address2_AR>IMBA للتجارة</a:Address2_AR>
                   <a:EmiratesID>7</a:EmiratesID>
                   <a:Emirates>Ras Al Khaimah</a:Emirates>
                   <a:Emirates_AR>رأس الخيمة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.75083333</a:Latitude>
                   <a:Longitude>55.97539167</a:Longitude>
                   <a:Landmark>IMBA Trading</a:Landmark>
                   <a:Landmark_AR>IMBA للتجارة</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Qusaidat</a:Area>
                   <a:AreaID>1140</a:AreaID>
                   <a:Area_AR>القصيدات</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:01:41</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:18</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1042</a:LocationID>
                   <a:Title>EMARAT Petroleum Station</a:Title>
                   <a:Title_AR>محطة بترول أدنوك</a:Title_AR>
                   <a:Address1>RAK Coop</a:Address1>
                   <a:Address1_AR>جمعية راس الخيمة</a:Address1_AR>
                   <a:Address2>RAK Coop</a:Address2>
                   <a:Address2_AR>جمعية راس الخيمة</a:Address2_AR>
                   <a:EmiratesID>7</a:EmiratesID>
                   <a:Emirates>Ras Al Khaimah</a:Emirates>
                   <a:Emirates_AR>رأس الخيمة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.46508056</a:Latitude>
                   <a:Longitude>55.97960833</a:Longitude>
                   <a:Landmark>RAK Coop</a:Landmark>
                   <a:Landmark_AR>جمعية راس الخيمة</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Adhan</a:Area>
                   <a:AreaID>1141</a:AreaID>
                   <a:Area_AR>ادهان</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:01:42</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:17</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1043</a:LocationID>
                   <a:Title>EMARAT Petroleum Station</a:Title>
                   <a:Title_AR>محطة بترول أدنوك</a:Title_AR>
                   <a:Address1>Concord Residence</a:Address1>
                   <a:Address1_AR>كونكورد ريزيدنس</a:Address1_AR>
                   <a:Address2>Concord Residence</a:Address2>
                   <a:Address2_AR>كونكورد ريزيدنس</a:Address2_AR>
                   <a:EmiratesID>7</a:EmiratesID>
                   <a:Emirates>Ras Al Khaimah</a:Emirates>
                   <a:Emirates_AR>رأس الخيمة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.76416667</a:Latitude>
                   <a:Longitude>55.97177778</a:Longitude>
                   <a:Landmark>Concord Residence</a:Landmark>
                   <a:Landmark_AR>كونكورد ريزيدنس</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Qusaidat</a:Area>
                   <a:AreaID>1140</a:AreaID>
                   <a:Area_AR>القصيدات</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:01:41</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:18</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1044</a:LocationID>
                   <a:Title>Lulu Center</a:Title>
                   <a:Title_AR>مركز اللولو</a:Title_AR>
                   <a:Address1>Al Manar Mall</a:Address1>
                   <a:Address1_AR>المنار مول</a:Address1_AR>
                   <a:Address2>Al Manar Mall</a:Address2>
                   <a:Address2_AR>المنار مول</a:Address2_AR>
                   <a:EmiratesID>7</a:EmiratesID>
                   <a:Emirates>Ras Al Khaimah</a:Emirates>
                   <a:Emirates_AR>رأس الخيمة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.791889</a:Latitude>
                   <a:Longitude>55.970597</a:Longitude>
                   <a:Landmark>Al Manar Mall</a:Landmark>
                   <a:Landmark_AR>المنار مول</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Nakheel RAK</a:Area>
                   <a:AreaID>1142</a:AreaID>
                   <a:Area_AR>النخيل رأس الخيمة</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:01:42</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:17</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1045</a:LocationID>
                   <a:Title>Manar Mall</a:Title>
                   <a:Title_AR>منار مول</a:Title_AR>
                   <a:Address1>City Hotel</a:Address1>
                   <a:Address1_AR>فندق سيتي</a:Address1_AR>
                   <a:Address2>City Hotel</a:Address2>
                   <a:Address2_AR>فندق سيتي</a:Address2_AR>
                   <a:EmiratesID>7</a:EmiratesID>
                   <a:Emirates>Ras Al Khaimah</a:Emirates>
                   <a:Emirates_AR>رأس الخيمة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.78444444</a:Latitude>
                   <a:Longitude>55.96583333</a:Longitude>
                   <a:Landmark>City Hotel</a:Landmark>
                   <a:Landmark_AR>فندق سيتي</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al uraibi</a:Area>
                   <a:AreaID>1143</a:AreaID>
                   <a:Area_AR>العريبي</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:01:42</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:18</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1046</a:LocationID>
                   <a:Title>RAK National Market</a:Title>
                   <a:Title_AR>سوق رأس الخيمة الوطني</a:Title_AR>
                   <a:Address1>Emarat Sports club</a:Address1>
                   <a:Address1_AR>نادي الإمارات الرياضي</a:Address1_AR>
                   <a:Address2>Emarat Sports club</a:Address2>
                   <a:Address2_AR>نادي الإمارات الرياضي</a:Address2_AR>
                   <a:EmiratesID>7</a:EmiratesID>
                   <a:Emirates>Ras Al Khaimah</a:Emirates>
                   <a:Emirates_AR>رأس الخيمة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.74589167</a:Latitude>
                   <a:Longitude>55.93036944</a:Longitude>
                   <a:Landmark>Emarat Sports club</a:Landmark>
                   <a:Landmark_AR>نادي الإمارات الرياضي</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL DHAIT NORTH</a:Area>
                   <a:AreaID>1144</a:AreaID>
                   <a:Area_AR>الظيت الشمالي</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:01:42</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:19</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1047</a:LocationID>
                   <a:Title>RAK National Market</a:Title>
                   <a:Title_AR>سوق رأس الخيمة الوطني</a:Title_AR>
                   <a:Address1>Ice Land</a:Address1>
                   <a:Address1_AR>ايس لاند</a:Address1_AR>
                   <a:Address2>Ice Land</a:Address2>
                   <a:Address2_AR>ايس لاند</a:Address2_AR>
                   <a:EmiratesID>7</a:EmiratesID>
                   <a:Emirates>Ras Al Khaimah</a:Emirates>
                   <a:Emirates_AR>رأس الخيمة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.71190833</a:Latitude>
                   <a:Longitude>55.81918333</a:Longitude>
                   <a:Landmark>Ice Land</a:Landmark>
                   <a:Landmark_AR>ايس لاند</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Jaziraa Al Hamra</a:Area>
                   <a:AreaID>1145</a:AreaID>
                   <a:Area_AR>الجزيرة الحمراء</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:01:43</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:13</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1048</a:LocationID>
                   <a:Title>Zayed Center</a:Title>
                   <a:Title_AR>مركز زايد</a:Title_AR>
                   <a:Address1>Al Naeem Shopping center</a:Address1>
                   <a:Address1_AR>مركز النعيم التجاري</a:Address1_AR>
                   <a:Address2>Al Naeem Shopping center</a:Address2>
                   <a:Address2_AR>مركز النعيم التجاري</a:Address2_AR>
                   <a:EmiratesID>7</a:EmiratesID>
                   <a:Emirates>Ras Al Khaimah</a:Emirates>
                   <a:Emirates_AR>رأس الخيمة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.72027778</a:Latitude>
                   <a:Longitude>55.91666667</a:Longitude>
                   <a:Landmark>Al Naeem Shopping center</a:Landmark>
                   <a:Landmark_AR>مركز النعيم التجاري</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Dhait South</a:Area>
                   <a:AreaID>1146</a:AreaID>
                   <a:Area_AR>الظيت الجنوبي</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:01:43</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:14</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1049</a:LocationID>
                   <a:Title>RAK National Market</a:Title>
                   <a:Title_AR>أسواق رأس الخيمة الوطنية</a:Title_AR>
                   <a:Address1>Saqr Park</a:Address1>
                   <a:Address1_AR>حديقة صقر</a:Address1_AR>
                   <a:Address2>Saqr Park</a:Address2>
                   <a:Address2_AR>حديقة صقر</a:Address2_AR>
                   <a:EmiratesID>7</a:EmiratesID>
                   <a:Emirates>Ras Al Khaimah</a:Emirates>
                   <a:Emirates_AR>رأس الخيمة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.70686667</a:Latitude>
                   <a:Longitude>55.96916944</a:Longitude>
                   <a:Landmark>Saqr Park</a:Landmark>
                   <a:Landmark_AR>حديقة صقر</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Kharran</a:Area>
                   <a:AreaID>1147</a:AreaID>
                   <a:Area_AR>الخران</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:01:43</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:13</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1050</a:LocationID>
                   <a:Title>Opposite RAK Municipality</a:Title>
                   <a:Title_AR>مقابل بلدية رأس الخيمة</a:Title_AR>
                   <a:Address1>Aramex</a:Address1>
                   <a:Address1_AR>ارامكس</a:Address1_AR>
                   <a:Address2>Aramex</a:Address2>
                   <a:Address2_AR>ارامكس</a:Address2_AR>
                   <a:EmiratesID>7</a:EmiratesID>
                   <a:Emirates>Ras Al Khaimah</a:Emirates>
                   <a:Emirates_AR>رأس الخيمة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.78718611</a:Latitude>
                   <a:Longitude>55.94201667</a:Longitude>
                   <a:Landmark>Aramex</a:Landmark>
                   <a:Landmark_AR>ارامكس</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>DAFAN AL KHOR</a:Area>
                   <a:AreaID>1148</a:AreaID>
                   <a:Area_AR>دفن الخور</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:01:44</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:13</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1051</a:LocationID>
                   <a:Title>RAK National Market</a:Title>
                   <a:Title_AR>أسواق رأس الخيمة الوطنية</a:Title_AR>
                   <a:Address1>Shaam residential area</a:Address1>
                   <a:Address1_AR>منطقة شعم السكنية</a:Address1_AR>
                   <a:Address2>Shaam residential area</a:Address2>
                   <a:Address2_AR>منطقة شعم السكنية</a:Address2_AR>
                   <a:EmiratesID>7</a:EmiratesID>
                   <a:Emirates>Ras Al Khaimah</a:Emirates>
                   <a:Emirates_AR>رأس الخيمة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>26.011175</a:Latitude>
                   <a:Longitude>56.08183333</a:Longitude>
                   <a:Landmark>Shaam residential area</a:Landmark>
                   <a:Landmark_AR>منطقة شعم السكنية</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Ghalilah</a:Area>
                   <a:AreaID>1149</a:AreaID>
                   <a:Area_AR>غليلة</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:01:44</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:12</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1052</a:LocationID>
                   <a:Title>RAK National Market</a:Title>
                   <a:Title_AR>أسواق رأس الخيمة الوطنية</a:Title_AR>
                   <a:Address1>RAK Sports Club</a:Address1>
                   <a:Address1_AR>نادي راس الخيمة الرياضي</a:Address1_AR>
                   <a:Address2>RAK Sports Club</a:Address2>
                   <a:Address2_AR>نادي راس الخيمة الرياضي</a:Address2_AR>
                   <a:EmiratesID>7</a:EmiratesID>
                   <a:Emirates>Ras Al Khaimah</a:Emirates>
                   <a:Emirates_AR>رأس الخيمة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.78559722</a:Latitude>
                   <a:Longitude>55.99853889</a:Longitude>
                   <a:Landmark>RAK Sports Club</a:Landmark>
                   <a:Landmark_AR>نادي راس الخيمة الرياضي</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Seih Al Uraibi</a:Area>
                   <a:AreaID>1150</a:AreaID>
                   <a:Area_AR>سيح العريبي</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:01:44</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:12</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1053</a:LocationID>
                   <a:Title>RAK Cooperative Society</a:Title>
                   <a:Title_AR>جمعية رأس الخيمة التعاونية</a:Title_AR>
                   <a:Address1>Masjid L'aamash</a:Address1>
                   <a:Address1_AR>مسجد لعماش</a:Address1_AR>
                   <a:Address2>Masjid L'aamash</a:Address2>
                   <a:Address2_AR>مسجد لعماش</a:Address2_AR>
                   <a:EmiratesID>7</a:EmiratesID>
                   <a:Emirates>Ras Al Khaimah</a:Emirates>
                   <a:Emirates_AR>رأس الخيمة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.87817222</a:Latitude>
                   <a:Longitude>56.03311111</a:Longitude>
                   <a:Landmark>Masjid L'aamash</a:Landmark>
                   <a:Landmark_AR>مسجد لعماش</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Rams</a:Area>
                   <a:AreaID>1151</a:AreaID>
                   <a:Area_AR>الرمس</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:01:45</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:11</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1054</a:LocationID>
                   <a:Title>Manama Hyper Market</a:Title>
                   <a:Title_AR>هايبرماركت المنامة</a:Title_AR>
                   <a:Address1>Adnoc petorl station</a:Address1>
                   <a:Address1_AR>محطة أدنوك</a:Address1_AR>
                   <a:Address2>Adnoc petorl station</a:Address2>
                   <a:Address2_AR>محطة أدنوك</a:Address2_AR>
                   <a:EmiratesID>7</a:EmiratesID>
                   <a:Emirates>Ras Al Khaimah</a:Emirates>
                   <a:Emirates_AR>رأس الخيمة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.801065</a:Latitude>
                   <a:Longitude>55.973673</a:Longitude>
                   <a:Landmark>Adnoc petorl station</a:Landmark>
                   <a:Landmark_AR>محطة أدنوك</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Seer</a:Area>
                   <a:AreaID>1152</a:AreaID>
                   <a:Area_AR>السير</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:01:45</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:11</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1055</a:LocationID>
                   <a:Title>Safeer Market</a:Title>
                   <a:Title_AR>سفير ماركت</a:Title_AR>
                   <a:Address1>Veiw hotel</a:Address1>
                   <a:Address1_AR>فندق فيو</a:Address1_AR>
                   <a:Address2>Veiw hotel</a:Address2>
                   <a:Address2_AR>فندق فيو</a:Address2_AR>
                   <a:EmiratesID>7</a:EmiratesID>
                   <a:Emirates>Ras Al Khaimah</a:Emirates>
                   <a:Emirates_AR>رأس الخيمة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.778343</a:Latitude>
                   <a:Longitude>55.937653</a:Longitude>
                   <a:Landmark>Veiw hotel</a:Landmark>
                   <a:Landmark_AR>فندق فيو</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>DAFAN AL KHOR</a:Area>
                   <a:AreaID>1148</a:AreaID>
                   <a:Area_AR>دفن الخور</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:01:45</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:12</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1056</a:LocationID>
                   <a:Title>Al Hadaf supermarket</a:Title>
                   <a:Title_AR>سوبرماركت الهدف</a:Title_AR>
                   <a:Address1>Al Mataf round about</a:Address1>
                   <a:Address1_AR>دوار المطاف</a:Address1_AR>
                   <a:Address2>Al Mataf round about</a:Address2>
                   <a:Address2_AR>دوار المطاف</a:Address2_AR>
                   <a:EmiratesID>7</a:EmiratesID>
                   <a:Emirates>Ras Al Khaimah</a:Emirates>
                   <a:Emirates_AR>رأس الخيمة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.813338</a:Latitude>
                   <a:Longitude>55.981599</a:Longitude>
                   <a:Landmark>Al Mataf round about</a:Landmark>
                   <a:Landmark_AR>دوار المطاف</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Sall</a:Area>
                   <a:AreaID>1153</a:AreaID>
                   <a:Area_AR>الصال</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:01:46</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:12</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1057</a:LocationID>
                   <a:Title>RAK National Market</a:Title>
                   <a:Title_AR>أسواق رأس الخيمة الوطنية</a:Title_AR>
                   <a:Address1>Masafi round about</a:Address1>
                   <a:Address1_AR>دوار مسافي</a:Address1_AR>
                   <a:Address2>Masafi round about</a:Address2>
                   <a:Address2_AR>دوار مسافي</a:Address2_AR>
                   <a:EmiratesID>7</a:EmiratesID>
                   <a:Emirates>Ras Al Khaimah</a:Emirates>
                   <a:Emirates_AR>رأس الخيمة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.295964</a:Latitude>
                   <a:Longitude>56.166741</a:Longitude>
                   <a:Landmark>Masafi round about</a:Landmark>
                   <a:Landmark_AR>دوار مسافي</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Masafi-Ras Al-Khaimah</a:Area>
                   <a:AreaID>1154</a:AreaID>
                   <a:Area_AR>مسافي - رأس الخيمة</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:02:40</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:07</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1058</a:LocationID>
                   <a:Title>Panda Supermarket</a:Title>
                   <a:Title_AR>سوبرماركت باندا</a:Title_AR>
                   <a:Address1>Acacia Hotel</a:Address1>
                   <a:Address1_AR>فندق أكاسيا</a:Address1_AR>
                   <a:Address2>Acacia Hotel</a:Address2>
                   <a:Address2_AR>فندق أكاسيا</a:Address2_AR>
                   <a:EmiratesID>7</a:EmiratesID>
                   <a:Emirates>Ras Al Khaimah</a:Emirates>
                   <a:Emirates_AR>رأس الخيمة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.65562</a:Latitude>
                   <a:Longitude>55.799424</a:Longitude>
                   <a:Landmark>Acacia Hotel</a:Landmark>
                   <a:Landmark_AR>فندق أكاسيا</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Jaziraa Al Hamra</a:Area>
                   <a:AreaID>1145</a:AreaID>
                   <a:Area_AR>الجزيرة الحمراء</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:03:30</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:06</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1059</a:LocationID>
                   <a:Title>Ras Al Khaimah Branch</a:Title>
                   <a:Title_AR>فرع رأس الخيمة</a:Title_AR>
                   <a:Address1>RAK Exibition Centre</a:Address1>
                   <a:Address1_AR>مركز راس الخيمة للمعارض</a:Address1_AR>
                   <a:Address2>RAK Exibition Centre</a:Address2>
                   <a:Address2_AR>مركز راس الخيمة للمعارض</a:Address2_AR>
                   <a:EmiratesID>7</a:EmiratesID>
                   <a:Emirates>Ras Al Khaimah</a:Emirates>
                   <a:Emirates_AR>رأس الخيمة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.797222</a:Latitude>
                   <a:Longitude>55.971667</a:Longitude>
                   <a:Landmark>RAK Exibition Centre</a:Landmark>
                   <a:Landmark_AR>مركز راس الخيمة للمعارض</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>Al Seer</a:Area>
                   <a:AreaID>1152</a:AreaID>
                   <a:Area_AR>السير</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:03:31</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:06</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1060</a:LocationID>
                   <a:Title>Ras Al Khaimah Ladies Branch</a:Title>
                   <a:Title_AR>رأس الخيمة فرع للسيدات</a:Title_AR>
                   <a:Address1>RAK Exibition Centre</a:Address1>
                   <a:Address1_AR>مركز راس الخيمة للمعارض</a:Address1_AR>
                   <a:Address2>RAK Exibition Centre</a:Address2>
                   <a:Address2_AR>مركز راس الخيمة للمعارض</a:Address2_AR>
                   <a:EmiratesID>7</a:EmiratesID>
                   <a:Emirates>Ras Al Khaimah</a:Emirates>
                   <a:Emirates_AR>رأس الخيمة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.797222</a:Latitude>
                   <a:Longitude>55.971667</a:Longitude>
                   <a:Landmark>RAK Exibition Centre</a:Landmark>
                   <a:Landmark_AR>مركز راس الخيمة للمعارض</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>Al Seer</a:Area>
                   <a:AreaID>1152</a:AreaID>
                   <a:Area_AR>السير</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:03:31</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:05</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1061</a:LocationID>
                   <a:Title>Khuzam Branch</a:Title>
                   <a:Title_AR>فرع خزام</a:Title_AR>
                   <a:Address1>The Modern RAK Private School</a:Address1>
                   <a:Address1_AR>مدرسة راس الخيمة الحديثة الخاصة</a:Address1_AR>
                   <a:Address2>The Modern RAK Private School</a:Address2>
                   <a:Address2_AR>مدرسة راس الخيمة الحديثة الخاصة</a:Address2_AR>
                   <a:EmiratesID>7</a:EmiratesID>
                   <a:Emirates>Ras Al Khaimah</a:Emirates>
                   <a:Emirates_AR>رأس الخيمة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.76972778</a:Latitude>
                   <a:Longitude>55.92285556</a:Longitude>
                   <a:Landmark>The Modern RAK Private School</a:Landmark>
                   <a:Landmark_AR>مدرسة راس الخيمة الحديثة الخاصة</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 8 PM</a:Timings>
                   <a:Area>DAFAN AL KHOR</a:Area>
                   <a:AreaID>1148</a:AreaID>
                   <a:Area_AR>دفن الخور</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 8 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:03:31</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:05</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1062</a:LocationID>
                   <a:Title>ADNOC Petroleum station</a:Title>
                   <a:Title_AR>محطة بترول أدنوك</a:Title_AR>
                   <a:Address1>Al Qasmi Hospital</a:Address1>
                   <a:Address1_AR>مستشفى القاسمي</a:Address1_AR>
                   <a:Address2>Al Qasmi Hospital</a:Address2>
                   <a:Address2_AR>مستشفى القاسمي</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.344722</a:Latitude>
                   <a:Longitude>55.4325</a:Longitude>
                   <a:Landmark>Al Qasmi Hospital</a:Landmark>
                   <a:Landmark_AR>مستشفى القاسمي</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Khezamia</a:Area>
                   <a:AreaID>1155</a:AreaID>
                   <a:Area_AR>الخزامية</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:04:19</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:04</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1063</a:LocationID>
                   <a:Title>ADNOC Petroleum station</a:Title>
                   <a:Title_AR>محطة بترول أدنوك</a:Title_AR>
                   <a:Address1>Sharjah Intenational Airport</a:Address1>
                   <a:Address1_AR>مطار الشارقة الدولي</a:Address1_AR>
                   <a:Address2>Sharjah Intenational Airport</a:Address2>
                   <a:Address2_AR>مطار الشارقة الدولي</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.320976</a:Latitude>
                   <a:Longitude>55.507731</a:Longitude>
                   <a:Landmark>Sharjah Intenational Airport</a:Landmark>
                   <a:Landmark_AR>مطار الشارقة الدولي</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Sharjah Intenational Airport</a:Area>
                   <a:AreaID>1156</a:AreaID>
                   <a:Area_AR>مطار الشارقة الدولي</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:04:19</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:05</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1064</a:LocationID>
                   <a:Title>ADNOC Petroleum station</a:Title>
                   <a:Title_AR>محطة بترول أدنوك</a:Title_AR>
                   <a:Address1>Matajer Shopping Center</a:Address1>
                   <a:Address1_AR>مركز متاجر للتسوق</a:Address1_AR>
                   <a:Address2>Matajer Shopping Center</a:Address2>
                   <a:Address2_AR>مركز متاجر للتسوق</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.38798889</a:Latitude>
                   <a:Longitude>55.41953611</a:Longitude>
                   <a:Landmark>Matajer Shopping Center</a:Landmark>
                   <a:Landmark_AR>مركز متاجر للتسوق</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL Mirgab</a:Area>
                   <a:AreaID>1157</a:AreaID>
                   <a:Area_AR>المرقاب</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:04:20</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:59</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1065</a:LocationID>
                   <a:Title>Al Habtoor Tower</a:Title>
                   <a:Title_AR>برج الحبتور</a:Title_AR>
                   <a:Address1>Aswaq Abu Hail</a:Address1>
                   <a:Address1_AR>اسواق ابوهيل</a:Address1_AR>
                   <a:Address2>Aswaq Abu Hail</a:Address2>
                   <a:Address2_AR>اسواق ابوهيل</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.33955278</a:Latitude>
                   <a:Longitude>55.38985278</a:Longitude>
                   <a:Landmark>Aswaq Abu Hail</a:Landmark>
                   <a:Landmark_AR>اسواق ابوهيل</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Nud</a:Area>
                   <a:AreaID>1158</a:AreaID>
                   <a:Area_AR>الند</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:04:20</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:04</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1066</a:LocationID>
                   <a:Title>Al Maya Super Market</a:Title>
                   <a:Title_AR>المايا سوبر ماركت</a:Title_AR>
                   <a:Address1>Masjid Faisal Khalfan Al Roomi</a:Address1>
                   <a:Address1_AR>مسجد فيصل خلفان الرومي</a:Address1_AR>
                   <a:Address2>Masjid Faisal Khalfan Al Roomi</a:Address2>
                   <a:Address2_AR>مسجد فيصل خلفان الرومي</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.300666</a:Latitude>
                   <a:Longitude>55.372953</a:Longitude>
                   <a:Landmark>Masjid Faisal Khalfan Al Roomi</a:Landmark>
                   <a:Landmark_AR>مسجد فيصل خلفان الرومي</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Nahda</a:Area>
                   <a:AreaID>1159</a:AreaID>
                   <a:Area_AR>النهدة</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:04:20</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:05</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1067</a:LocationID>
                   <a:Title>Sharjah City Center</a:Title>
                   <a:Title_AR>الشارقة سيتي سنتر</a:Title_AR>
                   <a:Address1>Gift Market</a:Address1>
                   <a:Address1_AR>اسواق الهدايا</a:Address1_AR>
                   <a:Address2>Gift Market</a:Address2>
                   <a:Address2_AR>اسواق الهدايا</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.324722</a:Latitude>
                   <a:Longitude>55.393333</a:Longitude>
                   <a:Landmark>Gift Market</a:Landmark>
                   <a:Landmark_AR>اسواق الهدايا</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>INDUSTRIAL AREA 1</a:Area>
                   <a:AreaID>1160</a:AreaID>
                   <a:Area_AR>1 منطقة صناعية</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:04:20</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:04</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1068</a:LocationID>
                   <a:Title>ADNOC Petroleum station</a:Title>
                   <a:Title_AR>محطة بترول أدنوك</a:Title_AR>
                   <a:Address1>Sharjah Tasjeel Village</a:Address1>
                   <a:Address1_AR>قرية تسجيل الشارقة</a:Address1_AR>
                   <a:Address2>Sharjah Tasjeel Village</a:Address2>
                   <a:Address2_AR>قرية تسجيل الشارقة</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.346028</a:Latitude>
                   <a:Longitude>55.474889</a:Longitude>
                   <a:Landmark>Sharjah Tasjeel Village</a:Landmark>
                   <a:Landmark_AR>قرية تسجيل الشارقة</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Shaikh Mohamed Bin Zayed road</a:Area>
                   <a:AreaID>1161</a:AreaID>
                   <a:Area_AR>شارع الشيخ محمد بن زايد</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:04:21</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:20:00</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1069</a:LocationID>
                   <a:Title>ADNOC Petroleum station</a:Title>
                   <a:Title_AR>محطة بترول أدنوك</a:Title_AR>
                   <a:Address1>Al Ghafia Masjid</a:Address1>
                   <a:Address1_AR>مسجد الغافية</a:Address1_AR>
                   <a:Address2>Al Ghafia Masjid</a:Address2>
                   <a:Address2_AR>مسجد الغافية</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.384722</a:Latitude>
                   <a:Longitude>55.441667</a:Longitude>
                   <a:Landmark>Al Ghafia Masjid</a:Landmark>
                   <a:Landmark_AR>مسجد الغافية</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Ghafia</a:Area>
                   <a:AreaID>1162</a:AreaID>
                   <a:Area_AR>الغافيه</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:04:21</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:59</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1070</a:LocationID>
                   <a:Title>ADNOC Petroleum station</a:Title>
                   <a:Title_AR>محطة بترول أدنوك</a:Title_AR>
                   <a:Address1>Al Tazaj Resturant</a:Address1>
                   <a:Address1_AR>مطعم الطازج</a:Address1_AR>
                   <a:Address2>Al Tazaj Resturant</a:Address2>
                   <a:Address2_AR>مطعم الطازج</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.353361</a:Latitude>
                   <a:Longitude>55.413028</a:Longitude>
                   <a:Landmark>Al Tazaj Resturant</a:Landmark>
                   <a:Landmark_AR>مطعم الطازج</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Dasman</a:Area>
                   <a:AreaID>1163</a:AreaID>
                   <a:Area_AR>داسمان</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:04:22</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:58</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1071</a:LocationID>
                   <a:Title>Ladan Internet Services</a:Title>
                   <a:Title_AR>لدن لخدمات الانترنت</a:Title_AR>
                   <a:Address1>Masjid Al Baraa Bin Malik</a:Address1>
                   <a:Address1_AR>مسجد البراء بن مالك</a:Address1_AR>
                   <a:Address2>Masjid Al Baraa Bin Malik</a:Address2>
                   <a:Address2_AR>مسجد البراء بن مالك</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.33697</a:Latitude>
                   <a:Longitude>55.394819</a:Longitude>
                   <a:Landmark>Masjid Al Baraa Bin Malik</a:Landmark>
                   <a:Landmark_AR>مسجد البراء بن مالك</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Abu Shagara</a:Area>
                   <a:AreaID>1164</a:AreaID>
                   <a:Area_AR>أبو شغارة</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:04:22</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:58</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1072</a:LocationID>
                   <a:Title>Lulu Hypermarket</a:Title>
                   <a:Title_AR>لولو هايبرماركت</a:Title_AR>
                   <a:Address1>Al Nahda new Park</a:Address1>
                   <a:Address1_AR>حديقة النهدة الجديدة</a:Address1_AR>
                   <a:Address2>Al Nahda new Park</a:Address2>
                   <a:Address2_AR>حديقة النهدة الجديدة</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.303235</a:Latitude>
                   <a:Longitude>55.374409</a:Longitude>
                   <a:Landmark>Al Nahda new Park</a:Landmark>
                   <a:Landmark_AR>حديقة النهدة الجديدة</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Nahda</a:Area>
                   <a:AreaID>1159</a:AreaID>
                   <a:Area_AR>النهدة</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:04:22</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:59</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1073</a:LocationID>
                   <a:Title>Lulu Centre</a:Title>
                   <a:Title_AR>مركز اللولو</a:Title_AR>
                   <a:Address1>Mubarak Center</a:Address1>
                   <a:Address1_AR>مبلرك سنتر</a:Address1_AR>
                   <a:Address2>Mubarak Center</a:Address2>
                   <a:Address2_AR>مبلرك سنتر</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.364444</a:Latitude>
                   <a:Longitude>55.392222</a:Longitude>
                   <a:Landmark>Mubarak Center</a:Landmark>
                   <a:Landmark_AR>مبلرك سنتر</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Naba'ah</a:Area>
                   <a:AreaID>1170</a:AreaID>
                   <a:Area_AR>النباعه</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:05:42</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:58</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1074</a:LocationID>
                   <a:Title>Lulu Hypermarket</a:Title>
                   <a:Title_AR>لولو هايبرماركت</a:Title_AR>
                   <a:Address1>Nissan Showroom</a:Address1>
                   <a:Address1_AR>معرض نيسان</a:Address1_AR>
                   <a:Address2>Nissan Showroom</a:Address2>
                   <a:Address2_AR>معرض نيسان</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.332222</a:Latitude>
                   <a:Longitude>55.399444</a:Longitude>
                   <a:Landmark>Nissan Showroom</a:Landmark>
                   <a:Landmark_AR>معرض نيسان</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>INDUSTRIAL AREA 4</a:Area>
                   <a:AreaID>1165</a:AreaID>
                   <a:Area_AR>منطقة صناعية 4</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:05:42</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:59</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1075</a:LocationID>
                   <a:Title>Lulu Hypermarket</a:Title>
                   <a:Title_AR>لولو هايبرماركت</a:Title_AR>
                   <a:Address1>Al Kuwait Round about</a:Address1>
                   <a:Address1_AR>دوّار الكويت</a:Address1_AR>
                   <a:Address2>Al Kuwait Round about</a:Address2>
                   <a:Address2_AR>دوّار الكويت</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.359612</a:Latitude>
                   <a:Longitude>55.405416</a:Longitude>
                   <a:Landmark>Al Kuwait Round about</a:Landmark>
                   <a:Landmark_AR>دوّار الكويت</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Maysloon</a:Area>
                   <a:AreaID>1166</a:AreaID>
                   <a:Area_AR>ميسلون</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:05:43</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:57</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1076</a:LocationID>
                   <a:Title>Macro Emirates Super Market</a:Title>
                   <a:Title_AR>سوبرماركت ماكرو الإمارات</a:Title_AR>
                   <a:Address1>Al Ansari Exchange</a:Address1>
                   <a:Address1_AR>الأنصاري للصرافة</a:Address1_AR>
                   <a:Address2>Al Ansari Exchange</a:Address2>
                   <a:Address2_AR>الأنصاري للصرافة</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.317222</a:Latitude>
                   <a:Longitude>55.413056</a:Longitude>
                   <a:Landmark>Al Ansari Exchange</a:Landmark>
                   <a:Landmark_AR>الأنصاري للصرافة</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>INDUSTRIAL AREA 6</a:Area>
                   <a:AreaID>1167</a:AreaID>
                   <a:Area_AR>6 منطقة صناعية</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:05:43</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:58</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1077</a:LocationID>
                   <a:Title>Manama Hyper Market</a:Title>
                   <a:Title_AR>المنامة هايبر ماركت</a:Title_AR>
                   <a:Address1>Pizza Hut</a:Address1>
                   <a:Address1_AR>بيتزا هت</a:Address1_AR>
                   <a:Address2>Pizza Hut</a:Address2>
                   <a:Address2_AR>بيتزا هت</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.35496667</a:Latitude>
                   <a:Longitude>55.38625556</a:Longitude>
                   <a:Landmark>Pizza Hut</a:Landmark>
                   <a:Landmark_AR>بيتزا هت</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Mareija</a:Area>
                   <a:AreaID>1168</a:AreaID>
                   <a:Area_AR>المريجة</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:05:44</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:53</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1078</a:LocationID>
                   <a:Title>Manama Hyper Market</a:Title>
                   <a:Title_AR>المنامة هايبر ماركت</a:Title_AR>
                   <a:Address1>fair point</a:Address1>
                   <a:Address1_AR>فير بوينت</a:Address1_AR>
                   <a:Address2>fair point</a:Address2>
                   <a:Address2_AR>فير بوينت</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.289758</a:Latitude>
                   <a:Longitude>55.445181</a:Longitude>
                   <a:Landmark>fair point</a:Landmark>
                   <a:Landmark_AR>فير بوينت</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>INDUSTRIAL AREA 15</a:Area>
                   <a:AreaID>1169</a:AreaID>
                   <a:Area_AR>منطقة صناعية 15</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:05:44</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:52</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1079</a:LocationID>
                   <a:Title>Manama Center</a:Title>
                   <a:Title_AR>منامة سنتر</a:Title_AR>
                   <a:Address1>Sharjah police headquarter</a:Address1>
                   <a:Address1_AR>القيادة العامة لشرطة الشارقة</a:Address1_AR>
                   <a:Address2>Sharjah police headquarter</a:Address2>
                   <a:Address2_AR>القيادة العامة لشرطة الشارقة</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.36523333</a:Latitude>
                   <a:Longitude>55.40006111</a:Longitude>
                   <a:Landmark>Sharjah police headquarter</a:Landmark>
                   <a:Landmark_AR>القيادة العامة لشرطة الشارقة</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Naba'ah</a:Area>
                   <a:AreaID>1170</a:AreaID>
                   <a:Area_AR>النباعه</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:05:45</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:51</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1080</a:LocationID>
                   <a:Title>Mega Mall</a:Title>
                   <a:Title_AR>ميجا مول</a:Title_AR>
                   <a:Address1>Emirates Institute for Banking and financial services</a:Address1>
                   <a:Address1_AR>معهد الإمارات للدراسات المصرفية والمالية</a:Address1_AR>
                   <a:Address2>Emirates Institute for Banking and financial services</a:Address2>
                   <a:Address2_AR>معهد الإمارات للدراسات المصرفية والمالية</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.344722</a:Latitude>
                   <a:Longitude>55.398611</a:Longitude>
                   <a:Landmark>Emirates Institute for Banking and financial services</a:Landmark>
                   <a:Landmark_AR>معهد الإمارات للدراسات المصرفية والمالية</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL BU DANIQ</a:Area>
                   <a:AreaID>1171</a:AreaID>
                   <a:Area_AR>أبو دنق</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:05:45</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:51</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1081</a:LocationID>
                   <a:Title>Pan Emirates</a:Title>
                   <a:Title_AR>حول الإمارات</a:Title_AR>
                   <a:Address1>Nissan Showroom</a:Address1>
                   <a:Address1_AR>معرض نيسان</a:Address1_AR>
                   <a:Address2>Nissan Showroom</a:Address2>
                   <a:Address2_AR>معرض نيسان</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.33185556</a:Latitude>
                   <a:Longitude>55.40252778</a:Longitude>
                   <a:Landmark>Nissan Showroom</a:Landmark>
                   <a:Landmark_AR>معرض نيسان</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>INDUSTRIAL AREA 4</a:Area>
                   <a:AreaID>1165</a:AreaID>
                   <a:Area_AR>منطقة صناعية 4</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:05:45</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:52</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1082</a:LocationID>
                   <a:Title>Rolla Mall</a:Title>
                   <a:Title_AR>الرولة مول</a:Title_AR>
                   <a:Address1>Rolla Square</a:Address1>
                   <a:Address1_AR>مربع الرولة</a:Address1_AR>
                   <a:Address2>Rolla Square</a:Address2>
                   <a:Address2_AR>مربع الرولة</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.358611</a:Latitude>
                   <a:Longitude>55.389444</a:Longitude>
                   <a:Landmark>Rolla Square</a:Landmark>
                   <a:Landmark_AR>مربع الرولة</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Ghuwair</a:Area>
                   <a:AreaID>1172</a:AreaID>
                   <a:Area_AR>الغوير</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:05:46</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:51</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1083</a:LocationID>
                   <a:Title>Sharjah Cooperative Society</a:Title>
                   <a:Title_AR>جمعية الشارقة التعاونية</a:Title_AR>
                   <a:Address1>Masjid Al Salam</a:Address1>
                   <a:Address1_AR>مسجد السلام</a:Address1_AR>
                   <a:Address2>Masjid Al Salam</a:Address2>
                   <a:Address2_AR>مسجد السلام</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.332006</a:Latitude>
                   <a:Longitude>55.395939</a:Longitude>
                   <a:Landmark>Masjid Al Salam</a:Landmark>
                   <a:Landmark_AR>مسجد السلام</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Abu Shagara</a:Area>
                   <a:AreaID>1164</a:AreaID>
                   <a:Area_AR>أبو شغارة</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:05:46</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:51</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1084</a:LocationID>
                   <a:Title>Sharjah Cooperative Society</a:Title>
                   <a:Title_AR>جمعية الشارقة التعاونية</a:Title_AR>
                   <a:Address1>Masjid Amr ibn Qais</a:Address1>
                   <a:Address1_AR>مسجد عمرو ابن قيس</a:Address1_AR>
                   <a:Address2>Masjid Amr ibn Qais</a:Address2>
                   <a:Address2_AR>مسجد عمرو ابن قيس</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.483611</a:Latitude>
                   <a:Longitude>55.531944</a:Longitude>
                   <a:Landmark>Masjid Amr ibn Qais</a:Landmark>
                   <a:Landmark_AR>مسجد عمرو ابن قيس</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Hamriya</a:Area>
                   <a:AreaID>1173</a:AreaID>
                   <a:Area_AR>الحمرية</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:05:46</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:51</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1085</a:LocationID>
                   <a:Title>Sharjah Cooperative Society</a:Title>
                   <a:Title_AR>جمعية الشارقة التعاونية</a:Title_AR>
                   <a:Address1>Al Dhaid roundabout</a:Address1>
                   <a:Address1_AR>دوار الذيد</a:Address1_AR>
                   <a:Address2>Al Dhaid roundabout</a:Address2>
                   <a:Address2_AR>دوار الذيد</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.280969</a:Latitude>
                   <a:Longitude>55.873089</a:Longitude>
                   <a:Landmark>Al Dhaid roundabout</a:Landmark>
                   <a:Landmark_AR>دوار الذيد</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Dhaid</a:Area>
                   <a:AreaID>1174</a:AreaID>
                   <a:Area_AR>الذيد</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:05:47</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:50</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1086</a:LocationID>
                   <a:Title>Sharjah Cooperative Society</a:Title>
                   <a:Title_AR>جمعية الشارقة التعاونية</a:Title_AR>
                   <a:Address1>ADNOC petrol station</a:Address1>
                   <a:Address1_AR>محطة أدنوك للبترول</a:Address1_AR>
                   <a:Address2>ADNOC petrol station</a:Address2>
                   <a:Address2_AR>محطة أدنوك للبترول</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.33513</a:Latitude>
                   <a:Longitude>55.372009</a:Longitude>
                   <a:Landmark>ADNOC petrol station</a:Landmark>
                   <a:Landmark_AR>محطة أدنوك للبترول</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL KHALEDIA SUBURB</a:Area>
                   <a:AreaID>1175</a:AreaID>
                   <a:Area_AR>ضاحية الخالدية</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:05:47</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:50</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1087</a:LocationID>
                   <a:Title>Sharjah Cooperative Society</a:Title>
                   <a:Title_AR>جمعية الشارقة التعاونية</a:Title_AR>
                   <a:Address1>Etisalat Al Nouf</a:Address1>
                   <a:Address1_AR>اتصالات النوف</a:Address1_AR>
                   <a:Address2>Etisalat Al Nouf</a:Address2>
                   <a:Address2_AR>اتصالات النوف</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.290833</a:Latitude>
                   <a:Longitude>55.5</a:Longitude>
                   <a:Landmark>Etisalat Al Nouf</a:Landmark>
                   <a:Landmark_AR>اتصالات النوف</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Qarayen 5</a:Area>
                   <a:AreaID>1176</a:AreaID>
                   <a:Area_AR>القرائن 5</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:05:48</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:43</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1088</a:LocationID>
                   <a:Title>Sharjah Cooperative Society</a:Title>
                   <a:Title_AR>جمعية الشارقة التعاونية</a:Title_AR>
                   <a:Address1>Masjid Al Fayha</a:Address1>
                   <a:Address1_AR>مسجد الفيحاء</a:Address1_AR>
                   <a:Address2>Masjid Al Fayha</a:Address2>
                   <a:Address2_AR>مسجد الفيحاء</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.35805556</a:Latitude>
                   <a:Longitude>55.40805556</a:Longitude>
                   <a:Landmark>Masjid Al Fayha</a:Landmark>
                   <a:Landmark_AR>مسجد الفيحاء</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Fayha</a:Area>
                   <a:AreaID>1177</a:AreaID>
                   <a:Area_AR>الفيحاء</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:05:48</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:43</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1089</a:LocationID>
                   <a:Title>Sharjah Cooperative Society</a:Title>
                   <a:Title_AR>جمعية الشارقة التعاونية</a:Title_AR>
                   <a:Address1>Masjid Al Sahaba</a:Address1>
                   <a:Address1_AR>مسجد الصحابة</a:Address1_AR>
                   <a:Address2>Masjid Al Sahaba</a:Address2>
                   <a:Address2_AR>مسجد الصحابة</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.346111</a:Latitude>
                   <a:Longitude>55.4225</a:Longitude>
                   <a:Landmark>Masjid Al Sahaba</a:Landmark>
                   <a:Landmark_AR>مسجد الصحابة</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Abar</a:Area>
                   <a:AreaID>1178</a:AreaID>
                   <a:Area_AR>الآبار</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:05:49</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:43</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1090</a:LocationID>
                   <a:Title>Sharjah Cooperative Society</a:Title>
                   <a:Title_AR>جمعية الشارقة التعاونية</a:Title_AR>
                   <a:Address1>Maliha Police station</a:Address1>
                   <a:Address1_AR>مركز شرطة مليحة</a:Address1_AR>
                   <a:Address2>Maliha Police station</a:Address2>
                   <a:Address2_AR>مركز شرطة مليحة</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.134722</a:Latitude>
                   <a:Longitude>55.883611</a:Longitude>
                   <a:Landmark>Maliha Police station</a:Landmark>
                   <a:Landmark_AR>مركز شرطة مليحة</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Malaiha</a:Area>
                   <a:AreaID>1179</a:AreaID>
                   <a:Area_AR>المليحة</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:05:49</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:44</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1091</a:LocationID>
                   <a:Title>Sharjah Cooperative Society</a:Title>
                   <a:Title_AR>جمعية الشارقة التعاونية</a:Title_AR>
                   <a:Address1>Masjid Zaid Ibn Arqam</a:Address1>
                   <a:Address1_AR>مسجد زيد ابن أرقم</a:Address1_AR>
                   <a:Address2>Masjid Zaid Ibn Arqam</a:Address2>
                   <a:Address2_AR>مسجد زيد ابن أرقم</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.388611</a:Latitude>
                   <a:Longitude>55.434722</a:Longitude>
                   <a:Landmark>Masjid Zaid Ibn Arqam</a:Landmark>
                   <a:Landmark_AR>مسجد زيد ابن أرقم</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Nekhailat</a:Area>
                   <a:AreaID>1180</a:AreaID>
                   <a:Area_AR>النخيلات</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:05:50</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:42</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1092</a:LocationID>
                   <a:Title>Sharjah Cooperative Society</a:Title>
                   <a:Title_AR>جمعية الشارقة التعاونية</a:Title_AR>
                   <a:Address1>Al Shaab Village</a:Address1>
                   <a:Address1_AR>قرية الشعب</a:Address1_AR>
                   <a:Address2>Al Shaab Village</a:Address2>
                   <a:Address2_AR>قرية الشعب</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.370528</a:Latitude>
                   <a:Longitude>55.426389</a:Longitude>
                   <a:Landmark>Al Shaab Village</a:Landmark>
                   <a:Landmark_AR>قرية الشعب</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Jazzat</a:Area>
                   <a:AreaID>1181</a:AreaID>
                   <a:Area_AR>الجزات</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:05:50</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:42</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1093</a:LocationID>
                   <a:Title>Sharjah Cooperative Society</a:Title>
                   <a:Title_AR>جمعية الشارقة التعاونية</a:Title_AR>
                   <a:Address1>Wasit Youth Center</a:Address1>
                   <a:Address1_AR>مركز ناشئة واسط</a:Address1_AR>
                   <a:Address2>Wasit Youth Center</a:Address2>
                   <a:Address2_AR>مركز ناشئة واسط</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.348333</a:Latitude>
                   <a:Longitude>55.461389</a:Longitude>
                   <a:Landmark>Wasit Youth Center</a:Landmark>
                   <a:Landmark_AR>مركز ناشئة واسط</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Sweihat</a:Area>
                   <a:AreaID>1182</a:AreaID>
                   <a:Area_AR>السويحات</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:05:50</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:43</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1094</a:LocationID>
                   <a:Title>Sharjah Cooperative Society</a:Title>
                   <a:Title_AR>جمعية الشارقة التعاونية</a:Title_AR>
                   <a:Address1>Masjid Al Huda</a:Address1>
                   <a:Address1_AR>مسجد الهدى</a:Address1_AR>
                   <a:Address2>Masjid Al Huda</a:Address2>
                   <a:Address2_AR>مسجد الهدى</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.052867</a:Latitude>
                   <a:Longitude>56.348564</a:Longitude>
                   <a:Landmark>Masjid Al Huda</a:Landmark>
                   <a:Landmark_AR>مسجد الهدى</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Kalba</a:Area>
                   <a:AreaID>1183</a:AreaID>
                   <a:Area_AR>كلباء</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:05:51</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:41</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1095</a:LocationID>
                   <a:Title>Sharjah Cooperative Society</a:Title>
                   <a:Title_AR>جمعية الشارقة التعاونية</a:Title_AR>
                   <a:Address1>Al Madam roundabout</a:Address1>
                   <a:Address1_AR>دوار المدام</a:Address1_AR>
                   <a:Address2>Al Madam roundabout</a:Address2>
                   <a:Address2_AR>دوار المدام</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.969722</a:Latitude>
                   <a:Longitude>55.776944</a:Longitude>
                   <a:Landmark>Al Madam roundabout</a:Landmark>
                   <a:Landmark_AR>دوار المدام</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Madam</a:Area>
                   <a:AreaID>1184</a:AreaID>
                   <a:Area_AR>المدام</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:05:51</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:42</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1096</a:LocationID>
                   <a:Title>Sharjah Cooperative Society</a:Title>
                   <a:Title_AR>جمعية الشارقة التعاونية</a:Title_AR>
                   <a:Address1>Al Thameed helth center</a:Address1>
                   <a:Address1_AR>مركز ناشئة الثميد الصحي</a:Address1_AR>
                   <a:Address2>Al Thameed helth center</a:Address2>
                   <a:Address2_AR>مركز ناشئة الثميد الصحي</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.01409722</a:Latitude>
                   <a:Longitude>55.87538889</a:Longitude>
                   <a:Landmark>Al Thameed helth center</a:Landmark>
                   <a:Landmark_AR>مركز ناشئة الثميد الصحي</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Thameed</a:Area>
                   <a:AreaID>1185</a:AreaID>
                   <a:Area_AR>الثميد</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:05:51</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:43</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1097</a:LocationID>
                   <a:Title>Sharjah Cooperative Society</a:Title>
                   <a:Title_AR>جمعية الشارقة التعاونية</a:Title_AR>
                   <a:Address1>Dibba Al Hoson police station</a:Address1>
                   <a:Address1_AR>مرطز شرطة دبا الحصن</a:Address1_AR>
                   <a:Address2>Dibba Al Hoson police station</a:Address2>
                   <a:Address2_AR>مرطز شرطة دبا الحصن</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.613778</a:Latitude>
                   <a:Longitude>56.275805</a:Longitude>
                   <a:Landmark>Dibba Al Hoson police station</a:Landmark>
                   <a:Landmark_AR>مرطز شرطة دبا الحصن</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Dibba Al Hisn</a:Area>
                   <a:AreaID>1186</a:AreaID>
                   <a:Area_AR>دبا الحصن</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:05:52</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:37</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1098</a:LocationID>
                   <a:Title>Sharjah International Airport</a:Title>
                   <a:Title_AR>مطار الشارقة الدولي</a:Title_AR>
                   <a:Address1>Arrival hall</a:Address1>
                   <a:Address1_AR>مبنى الوصول</a:Address1_AR>
                   <a:Address2>Arrival hall</a:Address2>
                   <a:Address2_AR>مبنى الوصول</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.321667</a:Latitude>
                   <a:Longitude>55.520833</a:Longitude>
                   <a:Landmark>Arrival hall</a:Landmark>
                   <a:Landmark_AR>مبنى الوصول</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Sharjah Intenational Airport</a:Area>
                   <a:AreaID>1156</a:AreaID>
                   <a:Area_AR>مطار الشارقة الدولي</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:05:52</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:37</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1099</a:LocationID>
                   <a:Title>Zulekha Hospital</a:Title>
                   <a:Title_AR>مستشفى زليخة</a:Title_AR>
                   <a:Address1>Masjid Butaina</a:Address1>
                   <a:Address1_AR>مسجد البطينة</a:Address1_AR>
                   <a:Address2>Masjid Butaina</a:Address2>
                   <a:Address2_AR>مسجد البطينة</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.368889</a:Latitude>
                   <a:Longitude>55.404722</a:Longitude>
                   <a:Landmark>Masjid Butaina</a:Landmark>
                   <a:Landmark_AR>مسجد البطينة</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Nasserya</a:Area>
                   <a:AreaID>1187</a:AreaID>
                   <a:Area_AR>الناصرية</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:05:53</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:36</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1100</a:LocationID>
                   <a:Title>Carrefour</a:Title>
                   <a:Title_AR>كارفور</a:Title_AR>
                   <a:Address1>Ansari Exchange</a:Address1>
                   <a:Address1_AR>الانصاري للصرافة</a:Address1_AR>
                   <a:Address2>Ansari Exchange</a:Address2>
                   <a:Address2_AR>الانصاري للصرافة</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.32888889</a:Latitude>
                   <a:Longitude>55.37444444</a:Longitude>
                   <a:Landmark>Ansari Exchange</a:Landmark>
                   <a:Landmark_AR>الانصاري للصرافة</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Majaz 3</a:Area>
                   <a:AreaID>1188</a:AreaID>
                   <a:Area_AR>المجاز 3</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:05:53</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:37</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1101</a:LocationID>
                   <a:Title>Safeer Market</a:Title>
                   <a:Title_AR>سفير ماركت</a:Title_AR>
                   <a:Address1>Al Zahra Hospital</a:Address1>
                   <a:Address1_AR>مستشفى الزهراء</a:Address1_AR>
                   <a:Address2>Al Zahra Hospital</a:Address2>
                   <a:Address2_AR>مستشفى الزهراء</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.36146111</a:Latitude>
                   <a:Longitude>55.39236667</a:Longitude>
                   <a:Landmark>Al Zahra Hospital</a:Landmark>
                   <a:Landmark_AR>مستشفى الزهراء</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Ghuwair</a:Area>
                   <a:AreaID>1172</a:AreaID>
                   <a:Area_AR>الغوير</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:05:53</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:38</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1102</a:LocationID>
                   <a:Title>Safeer Market</a:Title>
                   <a:Title_AR>سفير ماركت</a:Title_AR>
                   <a:Address1>Banks Building</a:Address1>
                   <a:Address1_AR>بناية البنوك</a:Address1_AR>
                   <a:Address2>Banks Building</a:Address2>
                   <a:Address2_AR>بناية البنوك</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.354784</a:Latitude>
                   <a:Longitude>56.349565</a:Longitude>
                   <a:Landmark>Banks Building</a:Landmark>
                   <a:Landmark_AR>بناية البنوك</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>Khor fakkan</a:Area>
                   <a:AreaID>1189</a:AreaID>
                   <a:Area_AR>خور فكان</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:05:54</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:36</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1103</a:LocationID>
                   <a:Title>Safeer Market</a:Title>
                   <a:Title_AR>سفير ماركت</a:Title_AR>
                   <a:Address1>Al Mukhtar Bakery</a:Address1>
                   <a:Address1_AR>مخبز المختار</a:Address1_AR>
                   <a:Address2>Al Mukhtar Bakery</a:Address2>
                   <a:Address2_AR>مخبز المختار</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.309424</a:Latitude>
                   <a:Longitude>55.378623</a:Longitude>
                   <a:Landmark>Al Mukhtar Bakery</a:Landmark>
                   <a:Landmark_AR>مخبز المختار</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>INDUSTRIAL AREA 7</a:Area>
                   <a:AreaID>1190</a:AreaID>
                   <a:Area_AR>منطقة صناعية 7</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:05:54</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:36</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1104</a:LocationID>
                   <a:Title>Safeer Market</a:Title>
                   <a:Title_AR>سفير ماركت</a:Title_AR>
                   <a:Address1>Carrefour Express Al Khan</a:Address1>
                   <a:Address1_AR>كارفور إكسبرس الخان</a:Address1_AR>
                   <a:Address2>Carrefour Express Al Khan</a:Address2>
                   <a:Address2_AR>كارفور إكسبرس الخان</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.325541</a:Latitude>
                   <a:Longitude>55.377523</a:Longitude>
                   <a:Landmark>Carrefour Express Al Khan</a:Landmark>
                   <a:Landmark_AR>كارفور إكسبرس الخان</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Majaz 3</a:Area>
                   <a:AreaID>1188</a:AreaID>
                   <a:Area_AR>المجاز 3</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:05:54</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:36</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1105</a:LocationID>
                   <a:Title>Safeer Mall</a:Title>
                   <a:Title_AR>سفير ماركت</a:Title_AR>
                   <a:Address1>Emax Electronics</a:Address1>
                   <a:Address1_AR>إ ماكس للالكترونيات</a:Address1_AR>
                   <a:Address2>Emax Electronics</a:Address2>
                   <a:Address2_AR>إ ماكس للالكترونيات</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.332578</a:Latitude>
                   <a:Longitude>55.392214</a:Longitude>
                   <a:Landmark>Emax Electronics</a:Landmark>
                   <a:Landmark_AR>إ ماكس للالكترونيات</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Majaz 1</a:Area>
                   <a:AreaID>1191</a:AreaID>
                   <a:Area_AR>المجاز 1</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:05:55</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:30</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1106</a:LocationID>
                   <a:Title>Safeer Market</a:Title>
                   <a:Title_AR>سفير ماركت</a:Title_AR>
                   <a:Address1>Sharjah english school</a:Address1>
                   <a:Address1_AR>مدرسة الشارقة الإنجليزية</a:Address1_AR>
                   <a:Address2>Sharjah english school</a:Address2>
                   <a:Address2_AR>مدرسة الشارقة الإنجليزية</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.27856111</a:Latitude>
                   <a:Longitude>55.45929722</a:Longitude>
                   <a:Landmark>Sharjah english school</a:Landmark>
                   <a:Landmark_AR>مدرسة الشارقة الإنجليزية</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>INDUSTRIAL AREA 17</a:Area>
                   <a:AreaID>1192</a:AreaID>
                   <a:Area_AR>منطقة صناعية 17</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:05:55</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:35</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1107</a:LocationID>
                   <a:Title>Safeer Market</a:Title>
                   <a:Title_AR>سفير ماركت</a:Title_AR>
                   <a:Address1>Al Musalla Health Center</a:Address1>
                   <a:Address1_AR>المركز الصحي المصلى</a:Address1_AR>
                   <a:Address2>Al Musalla Health Center</a:Address2>
                   <a:Address2_AR>المركز الصحي المصلى</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.068069</a:Latitude>
                   <a:Longitude>56.353987</a:Longitude>
                   <a:Landmark>Al Musalla Health Center</a:Landmark>
                   <a:Landmark_AR>المركز الصحي المصلى</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Kalba</a:Area>
                   <a:AreaID>1183</a:AreaID>
                   <a:Area_AR>كلباء</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:05:55</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:36</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1108</a:LocationID>
                   <a:Title>Nesto Hypermarket</a:Title>
                   <a:Title_AR>نستو هايبرماركت</a:Title_AR>
                   <a:Address1>Zulikha Hospital</a:Address1>
                   <a:Address1_AR>مستشفى زليخة</a:Address1_AR>
                   <a:Address2>Zulikha Hospital</a:Address2>
                   <a:Address2_AR>مستشفى زليخة</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.370623</a:Latitude>
                   <a:Longitude>55.404893</a:Longitude>
                   <a:Landmark>Zulikha Hospital</a:Landmark>
                   <a:Landmark_AR>مستشفى زليخة</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Bu Tina</a:Area>
                   <a:AreaID>1193</a:AreaID>
                   <a:Area_AR>بوطينة</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:05:56</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:31</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1109</a:LocationID>
                   <a:Title>Tuba Trading International</a:Title>
                   <a:Title_AR>طوبى العالمية للتجارة</a:Title_AR>
                   <a:Address1>Al Habtoor Motors Service Center</a:Address1>
                   <a:Address1_AR>مركز خدمة الحبتور للسيارات</a:Address1_AR>
                   <a:Address2>Al Habtoor Motors Service Center</a:Address2>
                   <a:Address2_AR>مركز خدمة الحبتور للسيارات</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.327025</a:Latitude>
                   <a:Longitude>55.40716111</a:Longitude>
                   <a:Landmark>Al Habtoor Motors Service Center</a:Landmark>
                   <a:Landmark_AR>مركز خدمة الحبتور للسيارات</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>INDUSTRIAL AREA 5</a:Area>
                   <a:AreaID>1194</a:AreaID>
                   <a:Area_AR>5 منطقة صناعية</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:05:56</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:30</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1110</a:LocationID>
                   <a:Title>Sarah Center</a:Title>
                   <a:Title_AR>سارة سنتر</a:Title_AR>
                   <a:Address1>Al Hisn Fort Museum</a:Address1>
                   <a:Address1_AR>متحف قلعة الحصن</a:Address1_AR>
                   <a:Address2>Al Hisn Fort Museum</a:Address2>
                   <a:Address2_AR>متحف قلعة الحصن</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.35964722</a:Latitude>
                   <a:Longitude>55.38548611</a:Longitude>
                   <a:Landmark>Al Hisn Fort Museum</a:Landmark>
                   <a:Landmark_AR>متحف قلعة الحصن</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Shuwaihean</a:Area>
                   <a:AreaID>1195</a:AreaID>
                   <a:Area_AR>الشويهين</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:05:56</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:30</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1111</a:LocationID>
                   <a:Title>Taj Al Madeena Supermarket</a:Title>
                   <a:Title_AR>سوبرماركت تاج المدينة</a:Title_AR>
                   <a:Address1>Hamriya Free Zone New Mosque</a:Address1>
                   <a:Address1_AR>المسجد الجديد في المنطقة الحرة في الحمرية</a:Address1_AR>
                   <a:Address2>Hamriya Free Zone New Mosque</a:Address2>
                   <a:Address2_AR>المسجد الجديد في المنطقة الحرة في الحمرية</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.4433</a:Latitude>
                   <a:Longitude>55.486656</a:Longitude>
                   <a:Landmark>Hamriya Free Zone New Mosque</a:Landmark>
                   <a:Landmark_AR>المسجد الجديد في المنطقة الحرة في الحمرية</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL HAMRIYAH FREE ZONE</a:Area>
                   <a:AreaID>1196</a:AreaID>
                   <a:Area_AR>المنطقة الحرة - الحمرية</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:05:57</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:29</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1112</a:LocationID>
                   <a:Title>UAE Exchange</a:Title>
                   <a:Title_AR>مركز الإمارات العربية المتحدة للصرافة</a:Title_AR>
                   <a:Address1>Khan Saheb market</a:Address1>
                   <a:Address1_AR>أسواق خان صاحب</a:Address1_AR>
                   <a:Address2>Khan Saheb market</a:Address2>
                   <a:Address2_AR>أسواق خان صاحب</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.305743</a:Latitude>
                   <a:Longitude>55.418468</a:Longitude>
                   <a:Landmark>Khan Saheb market</a:Landmark>
                   <a:Landmark_AR>أسواق خان صاحب</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Industrial Area 10</a:Area>
                   <a:AreaID>1197</a:AreaID>
                   <a:Area_AR>منطقة صناعية 10</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:05:57</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:29</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1113</a:LocationID>
                   <a:Title>ADNOC Petroleum station</a:Title>
                   <a:Title_AR>محطة بترول أدنوك</a:Title_AR>
                   <a:Address1>Cozmo travel</a:Address1>
                   <a:Address1_AR>كوزمو للسفريات</a:Address1_AR>
                   <a:Address2>Cozmo travel</a:Address2>
                   <a:Address2_AR>كوزمو للسفريات</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.34611944</a:Latitude>
                   <a:Longitude>56.34801667</a:Longitude>
                   <a:Landmark>Cozmo travel</a:Landmark>
                   <a:Landmark_AR>كوزمو للسفريات</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Khor fakkan</a:Area>
                   <a:AreaID>1189</a:AreaID>
                   <a:Area_AR>خور فكان</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:05:57</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:30</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1114</a:LocationID>
                   <a:Title>ADNOC Petroleum station</a:Title>
                   <a:Title_AR>محطة بترول أدنوك</a:Title_AR>
                   <a:Address1>Emirates road intersection</a:Address1>
                   <a:Address1_AR>تقاطع شارع الإمارات</a:Address1_AR>
                   <a:Address2>Emirates road intersection</a:Address2>
                   <a:Address2_AR>تقاطع شارع الإمارات</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.234485</a:Latitude>
                   <a:Longitude>55.574115</a:Longitude>
                   <a:Landmark>Emirates road intersection</a:Landmark>
                   <a:Landmark_AR>تقاطع شارع الإمارات</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Sharjah kalba road</a:Area>
                   <a:AreaID>1198</a:AreaID>
                   <a:Area_AR>مليحة - شارع الشارقة كلبا</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:05:58</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:29</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1115</a:LocationID>
                   <a:Title>Safeer Group Head office</a:Title>
                   <a:Title_AR>المكتب الرئيسي لمجموعة السفير</a:Title_AR>
                   <a:Address1>Sharjah City Center</a:Address1>
                   <a:Address1_AR>الشارقة سيتي سنتر</a:Address1_AR>
                   <a:Address2>Sharjah City Center</a:Address2>
                   <a:Address2_AR>الشارقة سيتي سنتر</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.322754</a:Latitude>
                   <a:Longitude>55.395681</a:Longitude>
                   <a:Landmark>Sharjah City Center</a:Landmark>
                   <a:Landmark_AR>الشارقة سيتي سنتر</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>INDUSTRIAL AREA 1</a:Area>
                   <a:AreaID>1160</a:AreaID>
                   <a:Area_AR>1 منطقة صناعية</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:05:58</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:29</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1116</a:LocationID>
                   <a:Title>UAE Exchange</a:Title>
                   <a:Title_AR>مركز الإمارات العربية المتحدة للصرافة</a:Title_AR>
                   <a:Address1>clock tower</a:Address1>
                   <a:Address1_AR>برج الساعه</a:Address1_AR>
                   <a:Address2>clock tower</a:Address2>
                   <a:Address2_AR>برج الساعه</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.356627</a:Latitude>
                   <a:Longitude>55.387726</a:Longitude>
                   <a:Landmark>clock tower</a:Landmark>
                   <a:Landmark_AR>برج الساعه</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Ghuwair</a:Area>
                   <a:AreaID>1172</a:AreaID>
                   <a:Area_AR>الغوير</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:05:58</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:29</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1117</a:LocationID>
                   <a:Title>Al Sama Al Zarqa Pharmacy</a:Title>
                   <a:Title_AR>صيدلية السماء الزرقاء</a:Title_AR>
                   <a:Address1>Big Bazar Supermarket and department store</a:Address1>
                   <a:Address1_AR>سوبرماركت و متجر البازار الكبير</a:Address1_AR>
                   <a:Address2>Big Bazar Supermarket and department store</a:Address2>
                   <a:Address2_AR>سوبرماركت و متجر البازار الكبير</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.305905</a:Latitude>
                   <a:Longitude>55.628122</a:Longitude>
                   <a:Landmark>Big Bazar Supermarket and department store</a:Landmark>
                   <a:Landmark_AR>سوبرماركت و متجر البازار الكبير</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL SAJA'A INDUSTRIAL SUBURB</a:Area>
                   <a:AreaID>1199</a:AreaID>
                   <a:Area_AR>ضاحية الصجعة الصناعية</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:05:59</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:24</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1118</a:LocationID>
                   <a:Title>Al Falah Exchange</a:Title>
                   <a:Title_AR>الفلاح للصرافة</a:Title_AR>
                   <a:Address1>Hibat Al Madina Supermarket</a:Address1>
                   <a:Address1_AR>سوبرماركت هبة المدينة</a:Address1_AR>
                   <a:Address2>Hibat Al Madina Supermarket</a:Address2>
                   <a:Address2_AR>سوبرماركت هبة المدينة</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.317398</a:Latitude>
                   <a:Longitude>55.633815</a:Longitude>
                   <a:Landmark>Hibat Al Madina Supermarket</a:Landmark>
                   <a:Landmark_AR>سوبرماركت هبة المدينة</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL SAJA'A INDUSTRIAL SUBURB</a:Area>
                   <a:AreaID>1199</a:AreaID>
                   <a:Area_AR>ضاحية الصجعة الصناعية</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:05:59</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:25</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1119</a:LocationID>
                   <a:Title>Sharjah Cooperative Society</a:Title>
                   <a:Title_AR>جمعية الشارقة التعاونية</a:Title_AR>
                   <a:Address1>Masjid Um Al Qura</a:Address1>
                   <a:Address1_AR>مسجد أم القرى</a:Address1_AR>
                   <a:Address2>Masjid Um Al Qura</a:Address2>
                   <a:Address2_AR>مسجد أم القرى</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.373628</a:Latitude>
                   <a:Longitude>55.399494</a:Longitude>
                   <a:Landmark>Masjid Um Al Qura</a:Landmark>
                   <a:Landmark_AR>مسجد أم القرى</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL QULAYA'AH</a:Area>
                   <a:AreaID>1200</a:AreaID>
                   <a:Area_AR>القليعة</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:05:59</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:24</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1120</a:LocationID>
                   <a:Title>ADNOC Petroleum station</a:Title>
                   <a:Title_AR>محطة بترول أدنوك</a:Title_AR>
                   <a:Address1>Kalba-Sharjah exit</a:Address1>
                   <a:Address1_AR>مخرج كلبا الشارقة</a:Address1_AR>
                   <a:Address2>Kalba-Sharjah exit</a:Address2>
                   <a:Address2_AR>مخرج كلبا الشارقة</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.255812</a:Latitude>
                   <a:Longitude>55.572038</a:Longitude>
                   <a:Landmark>Kalba-Sharjah exit</a:Landmark>
                   <a:Landmark_AR>مخرج كلبا الشارقة</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL BDAI'A SUBURB</a:Area>
                   <a:AreaID>1201</a:AreaID>
                   <a:Area_AR>ضاحية البديع</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:06:00</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:23</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1121</a:LocationID>
                   <a:Title>Talal Hypermarket</a:Title>
                   <a:Title_AR>هايبرماركت طلال</a:Title_AR>
                   <a:Address1>Mammut Building Systems FZC</a:Address1>
                   <a:Address1_AR>ماموت لأنظمة البناء</a:Address1_AR>
                   <a:Address2>Mammut Building Systems FZC</a:Address2>
                   <a:Address2_AR>ماموت لأنظمة البناء</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.44944</a:Latitude>
                   <a:Longitude>55.47988</a:Longitude>
                   <a:Landmark>Mammut Building Systems FZC</a:Landmark>
                   <a:Landmark_AR>ماموت لأنظمة البناء</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL HAMRIYAH FREE ZONE</a:Area>
                   <a:AreaID>1196</a:AreaID>
                   <a:Area_AR>المنطقة الحرة - الحمرية</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:06:51</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:23</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1122</a:LocationID>
                   <a:Title>Sharjah Branch</a:Title>
                   <a:Title_AR>فرع الشارقة</a:Title_AR>
                   <a:Address1>Ettihad Park</a:Address1>
                   <a:Address1_AR>ميدان الاتحاد</a:Address1_AR>
                   <a:Address2>Ettihad Park</a:Address2>
                   <a:Address2_AR>ميدان الاتحاد</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.347222</a:Latitude>
                   <a:Longitude>55.388611</a:Longitude>
                   <a:Landmark>Ettihad Park</a:Landmark>
                   <a:Landmark_AR>ميدان الاتحاد</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>Al Nud</a:Area>
                   <a:AreaID>1158</a:AreaID>
                   <a:Area_AR>الند</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:06:51</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>6</a:ServiceID>
                         <a:Title>Johara</a:Title>
                         <a:Title_AR>جوهرة</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:24</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1123</a:LocationID>
                   <a:Title>Wasit Road Branch</a:Title>
                   <a:Title_AR>فرع شارع واسط</a:Title_AR>
                   <a:Address1>Sharjah Cricket Stadium</a:Address1>
                   <a:Address1_AR>ملعب الشارقة للكركت</a:Address1_AR>
                   <a:Address2>Sharjah Cricket Stadium</a:Address2>
                   <a:Address2_AR>ملعب الشارقة للكركت</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.332133</a:Latitude>
                   <a:Longitude>55.423695</a:Longitude>
                   <a:Landmark>Sharjah Cricket Stadium</a:Landmark>
                   <a:Landmark_AR>ملعب الشارقة للكركت</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>INDUSTRIAL AREA 6</a:Area>
                   <a:AreaID>1167</a:AreaID>
                   <a:Area_AR>6 منطقة صناعية</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:06:51</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>6</a:ServiceID>
                         <a:Title>Johara</a:Title>
                         <a:Title_AR>جوهرة</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:23</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1124</a:LocationID>
                   <a:Title>Al Ghubaiba Ladies Branch</a:Title>
                   <a:Title_AR>فرع الغبيبة فرع للسيدات</a:Title_AR>
                   <a:Address1>United Women's Association</a:Address1>
                   <a:Address1_AR>جمعية الإتحاد النسائية</a:Address1_AR>
                   <a:Address2>United Women's Association</a:Address2>
                   <a:Address2_AR>جمعية الإتحاد النسائية</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.34188</a:Latitude>
                   <a:Longitude>55.41823333</a:Longitude>
                   <a:Landmark>United Women's Association</a:Landmark>
                   <a:Landmark_AR>جمعية الإتحاد النسائية</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>Al Ghubaiba</a:Area>
                   <a:AreaID>1054</a:AreaID>
                   <a:Area_AR>الغبيبة</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:06:52</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:22</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1125</a:LocationID>
                   <a:Title>Al Buhairah Branch</a:Title>
                   <a:Title_AR>فرع البحيرة</a:Title_AR>
                   <a:Address1>Al Fardan Center</a:Address1>
                   <a:Address1_AR>الفردان سنتر</a:Address1_AR>
                   <a:Address2>Al Fardan Center</a:Address2>
                   <a:Address2_AR>الفردان سنتر</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.32361</a:Latitude>
                   <a:Longitude>55.383</a:Longitude>
                   <a:Landmark>Al Fardan Center</a:Landmark>
                   <a:Landmark_AR>الفردان سنتر</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>AL MAJAZ</a:Area>
                   <a:AreaID>1202</a:AreaID>
                   <a:Area_AR>المجاز</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:06:52</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:22</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1126</a:LocationID>
                   <a:Title>Sharjah Clock Tower Branch</a:Title>
                   <a:Title_AR>فرع دوار الساعة الشارقة</a:Title_AR>
                   <a:Address1>Sharjah Police Head Quarter</a:Address1>
                   <a:Address1_AR>مبنى القيادة العامة لشرطة الشارقة</a:Address1_AR>
                   <a:Address2>Sharjah Police Head Quarter</a:Address2>
                   <a:Address2_AR>مبنى القيادة العامة لشرطة الشارقة</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.36196944</a:Latitude>
                   <a:Longitude>55.39755278</a:Longitude>
                   <a:Landmark>Sharjah Police Head Quarter</a:Landmark>
                   <a:Landmark_AR>مبنى القيادة العامة لشرطة الشارقة</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>Al Naba'ah</a:Area>
                   <a:AreaID>1170</a:AreaID>
                   <a:Area_AR>النباعه</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:06:53</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>6</a:ServiceID>
                         <a:Title>Johara</a:Title>
                         <a:Title_AR>جوهرة</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:23</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1127</a:LocationID>
                   <a:Title>Al Heera Ladies Branch</a:Title>
                   <a:Title_AR>فرع الحيرة للسيدات</a:Title_AR>
                   <a:Address1>ADNOC Service Station</a:Address1>
                   <a:Address1_AR>محطة ادنوك للبترول</a:Address1_AR>
                   <a:Address2>ADNOC Service Station</a:Address2>
                   <a:Address2_AR>محطة ادنوك للبترول</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.38848889</a:Latitude>
                   <a:Longitude>55.41897222</a:Longitude>
                   <a:Landmark>ADNOC Service Station</a:Landmark>
                   <a:Landmark_AR>محطة ادنوك للبترول</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>AL RIFA'AH - Sharjah</a:Area>
                   <a:AreaID>1203</a:AreaID>
                   <a:Area_AR>الرفاعة - الشارقة</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:06:57</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>6</a:ServiceID>
                         <a:Title>Johara</a:Title>
                         <a:Title_AR>جوهرة</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:17</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1128</a:LocationID>
                   <a:Title>Hamriya Free Zone Branch</a:Title>
                   <a:Title_AR>فرع المنطقة الحرة في الحمرية</a:Title_AR>
                   <a:Address1>Hamriya Free Zone</a:Address1>
                   <a:Address1_AR>المنطقة الحرة في الحمرية</a:Address1_AR>
                   <a:Address2>Hamriya Free Zone</a:Address2>
                   <a:Address2_AR>المنطقة الحرة في الحمرية</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.44925</a:Latitude>
                   <a:Longitude>55.47878889</a:Longitude>
                   <a:Landmark>Hamriya Free Zone</a:Landmark>
                   <a:Landmark_AR>المنطقة الحرة في الحمرية</a:Landmark_AR>
                   <a:Timings>Sunday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>AL HAMRIYAH FREE ZONE</a:Area>
                   <a:AreaID>1196</a:AreaID>
                   <a:Area_AR>المنطقة الحرة - الحمرية</a:Area_AR>
                   <a:Timings_AR>من الأحد إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:06:58</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>6</a:ServiceID>
                         <a:Title>Johara</a:Title>
                         <a:Title_AR>جوهرة</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:17</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1129</a:LocationID>
                   <a:Title>Al Dhaid Branch / Ladies Branch</a:Title>
                   <a:Title_AR>فرع الذيد</a:Title_AR>
                   <a:Address1>Al Dhaid round about</a:Address1>
                   <a:Address1_AR>دوّار الذيد</a:Address1_AR>
                   <a:Address2>Al Dhaid round about</a:Address2>
                   <a:Address2_AR>دوّار الذيد</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.279698</a:Latitude>
                   <a:Longitude>55.879864</a:Longitude>
                   <a:Landmark>Al Dhaid round about</a:Landmark>
                   <a:Landmark_AR>دوّار الذيد</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>Al Dhaid</a:Area>
                   <a:AreaID>1174</a:AreaID>
                   <a:Area_AR>الذيد</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:06:58</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:18</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1130</a:LocationID>
                   <a:Title>Al Madam Branch</a:Title>
                   <a:Title_AR>فرع المدام</a:Title_AR>
                   <a:Address1>Al Madam round about</a:Address1>
                   <a:Address1_AR>دوار المدام</a:Address1_AR>
                   <a:Address2>Al Madam round about</a:Address2>
                   <a:Address2_AR>دوار المدام</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>24.91988611</a:Latitude>
                   <a:Longitude>55.76705278</a:Longitude>
                   <a:Landmark>Al Madam round about</a:Landmark>
                   <a:Landmark_AR>دوار المدام</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>Al Madam</a:Area>
                   <a:AreaID>1184</a:AreaID>
                   <a:Area_AR>المدام</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:06:58</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:17</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1131</a:LocationID>
                   <a:Title>Al Moweleh Branch</a:Title>
                   <a:Title_AR>فرع المويلح</a:Title_AR>
                   <a:Address1>Aswaq Ramez</a:Address1>
                   <a:Address1_AR>أسواق رامز</a:Address1_AR>
                   <a:Address2>Aswaq Ramez</a:Address2>
                   <a:Address2_AR>أسواق رامز</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.303501</a:Latitude>
                   <a:Longitude>55.442544</a:Longitude>
                   <a:Landmark>Aswaq Ramez</a:Landmark>
                   <a:Landmark_AR>أسواق رامز</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>MUWAILIH COMMERCIAL</a:Area>
                   <a:AreaID>1204</a:AreaID>
                   <a:Area_AR>تجارية مويلح</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:06:59</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:17</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1132</a:LocationID>
                   <a:Title>Al Maha Building</a:Title>
                   <a:Title_AR>بناية المها</a:Title_AR>
                   <a:Address1>Masjid Al Falah</a:Address1>
                   <a:Address1_AR>مسجد الفلاح</a:Address1_AR>
                   <a:Address2>Masjid Al Falah</a:Address2>
                   <a:Address2_AR>مسجد الفلاح</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.30787222</a:Latitude>
                   <a:Longitude>55.46075833</a:Longitude>
                   <a:Landmark>Masjid Al Falah</a:Landmark>
                   <a:Landmark_AR>مسجد الفلاح</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>MUWAILIH COMMERCIAL</a:Area>
                   <a:AreaID>1204</a:AreaID>
                   <a:Area_AR>تجارية مويلح</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:06:59</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:16</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1133</a:LocationID>
                   <a:Title>Sahara Centre Branch</a:Title>
                   <a:Title_AR>فرع صحارى سنتر</a:Title_AR>
                   <a:Address1>Sahara Center</a:Address1>
                   <a:Address1_AR>صحارى سنتر</a:Address1_AR>
                   <a:Address2>Sahara Center</a:Address2>
                   <a:Address2_AR>صحارى سنتر</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.29777778</a:Latitude>
                   <a:Longitude>55.37222222</a:Longitude>
                   <a:Landmark>Sahara Center</a:Landmark>
                   <a:Landmark_AR>صحارى سنتر</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 10.00 AM – 10.00 PM.                                                                                                   Teller &amp; Customer services available until 05.00 PM.</a:Timings>
                   <a:Area>Al Nahda</a:Area>
                   <a:AreaID>1159</a:AreaID>
                   <a:Area_AR>النهدة</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس 10 صباحاً - 10 مساءً                                                                                               تتوفر خدمات المتعاملين والصراف حتى 05:00 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:06:59</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2021-09-15T15:42:48</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1134</a:LocationID>
                   <a:Title>Al Khan Branch</a:Title>
                   <a:Title_AR>فرع الخان</a:Title_AR>
                   <a:Address1>Sharjah Cooperative Society</a:Address1>
                   <a:Address1_AR>جمعية الشارقة التعاونية</a:Address1_AR>
                   <a:Address2>Sharjah Cooperative Society</a:Address2>
                   <a:Address2_AR>جمعية الشارقة التعاونية</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.33472222</a:Latitude>
                   <a:Longitude>55.3725</a:Longitude>
                   <a:Landmark>Sharjah Cooperative Society</a:Landmark>
                   <a:Landmark_AR>جمعية الشارقة التعاونية</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>Al Majaz 3</a:Area>
                   <a:AreaID>1188</a:AreaID>
                   <a:Area_AR>المجاز 3</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:07:00</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:15</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1135</a:LocationID>
                   <a:Title>Sharjah City Centre Branch</a:Title>
                   <a:Title_AR>فرع الشارقة سيتي سنتر</a:Title_AR>
                   <a:Address1>Sharjah City Center</a:Address1>
                   <a:Address1_AR>الشارقة سيتي سنتر</a:Address1_AR>
                   <a:Address2>Sharjah City Center</a:Address2>
                   <a:Address2_AR>الشارقة سيتي سنتر</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.325</a:Latitude>
                   <a:Longitude>55.39333333</a:Longitude>
                   <a:Landmark>Sharjah City Center</a:Landmark>
                   <a:Landmark_AR>الشارقة سيتي سنتر</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 10AM – 10PM</a:Timings>
                   <a:Area>INDUSTRIAL AREA 1</a:Area>
                   <a:AreaID>1160</a:AreaID>
                   <a:Area_AR>1 منطقة صناعية</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 10 صباحاً الى 10 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:07:00</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:16</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1136</a:LocationID>
                   <a:Title>Al Qarrayn Branch</a:Title>
                   <a:Title_AR>فرع القرائن</a:Title_AR>
                   <a:Address1>Sharjah Cooperative Society</a:Address1>
                   <a:Address1_AR>جمعية الشارقة التعاونية</a:Address1_AR>
                   <a:Address2>Sharjah Cooperative Society</a:Address2>
                   <a:Address2_AR>جمعية الشارقة التعاونية</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.290833</a:Latitude>
                   <a:Longitude>55.5</a:Longitude>
                   <a:Landmark>Sharjah Cooperative Society</a:Landmark>
                   <a:Landmark_AR>جمعية الشارقة التعاونية</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 08.00 AM – 08.00 PM.                                                                                                   Teller &amp; Customer services available until 05.00 PM.</a:Timings>
                   <a:Area>Al Qarayen 5</a:Area>
                   <a:AreaID>1176</a:AreaID>
                   <a:Area_AR>القرائن 5</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 8 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:07:00</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2021-09-15T12:06:56</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1137</a:LocationID>
                   <a:Title>Kalba Branch</a:Title>
                   <a:Title_AR>فرع كلباء</a:Title_AR>
                   <a:Address1>Sheikh Saeed Al Qasimi Palace</a:Address1>
                   <a:Address1_AR>قصر الشيخ سعيد القاسمي</a:Address1_AR>
                   <a:Address2>Sheikh Saeed Al Qasimi Palace</a:Address2>
                   <a:Address2_AR>قصر الشيخ سعيد القاسمي</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.069958</a:Latitude>
                   <a:Longitude>56.359889</a:Longitude>
                   <a:Landmark>Sheikh Saeed Al Qasimi Palace</a:Landmark>
                   <a:Landmark_AR>قصر الشيخ سعيد القاسمي</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>Kalba Cornich</a:Area>
                   <a:AreaID>1205</a:AreaID>
                   <a:Area_AR>كورنيش كلباء</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:07:01</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:11</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1138</a:LocationID>
                   <a:Title>Sharjah  Ladies Branch</a:Title>
                   <a:Title_AR>فرع الشارقة للسيدات</a:Title_AR>
                   <a:Address1>Ettihad Park</a:Address1>
                   <a:Address1_AR>ميدان الاتحاد</a:Address1_AR>
                   <a:Address2>Ettihad Park</a:Address2>
                   <a:Address2_AR>ميدان الاتحاد</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.347222</a:Latitude>
                   <a:Longitude>55.388611</a:Longitude>
                   <a:Landmark>Ettihad Park</a:Landmark>
                   <a:Landmark_AR>ميدان الاتحاد</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>Al Nud</a:Area>
                   <a:AreaID>1158</a:AreaID>
                   <a:Area_AR>الند</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:07:01</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:11</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1139</a:LocationID>
                   <a:Title>KhorFakkan Branch / Ladies Branch</a:Title>
                   <a:Title_AR>فرع خورفكان</a:Title_AR>
                   <a:Address1>Banks Building</a:Address1>
                   <a:Address1_AR>مجمع البنوك</a:Address1_AR>
                   <a:Address2>Banks Building</a:Address2>
                   <a:Address2_AR>مجمع البنوك</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.35458889</a:Latitude>
                   <a:Longitude>56.35084722</a:Longitude>
                   <a:Landmark>Banks Building</a:Landmark>
                   <a:Landmark_AR>مجمع البنوك</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Khor fakkan</a:Area>
                   <a:AreaID>1189</a:AreaID>
                   <a:Area_AR>خور فكان</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:07:01</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:12</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1140</a:LocationID>
                   <a:Title>Al Tawoun Branch</a:Title>
                   <a:Title_AR>فرع التعاون</a:Title_AR>
                   <a:Address1>Sharjah Expo center</a:Address1>
                   <a:Address1_AR>مركز اكسبو الشارقة</a:Address1_AR>
                   <a:Address2>Sharjah Expo center</a:Address2>
                   <a:Address2_AR>مركز اكسبو الشارقة</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.310558</a:Latitude>
                   <a:Longitude>55.370247</a:Longitude>
                   <a:Landmark>Sharjah Expo center</a:Landmark>
                   <a:Landmark_AR>مركز اكسبو الشارقة</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>Al Taawun</a:Area>
                   <a:AreaID>1206</a:AreaID>
                   <a:Area_AR>التعاون</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:07:02</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:12</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1141</a:LocationID>
                   <a:Title>Tasjeel village Branch</a:Title>
                   <a:Title_AR>فرع قرية تسجيل</a:Title_AR>
                   <a:Address1>Tasjeel village</a:Address1>
                   <a:Address1_AR>قرية تسجيل</a:Address1_AR>
                   <a:Address2>Tasjeel village</a:Address2>
                   <a:Address2_AR>قرية تسجيل</a:Address2_AR>
                   <a:EmiratesID>8</a:EmiratesID>
                   <a:Emirates>Sharjah</a:Emirates>
                   <a:Emirates_AR>الشارقة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.344082</a:Latitude>
                   <a:Longitude>55.473911</a:Longitude>
                   <a:Landmark>Tasjeel village</a:Landmark>
                   <a:Landmark_AR>قرية تسجيل</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>Shaikh Mohamed Bin Zayed road</a:Area>
                   <a:AreaID>1161</a:AreaID>
                   <a:Area_AR>شارع الشيخ محمد بن زايد</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:07:25</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:11</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1142</a:LocationID>
                   <a:Title>Lulu Hypermarket</a:Title>
                   <a:Title_AR>لولو هايبرماركت</a:Title_AR>
                   <a:Address1>Al Madeena Police Stations</a:Address1>
                   <a:Address1_AR>مركز شرطة المدينة</a:Address1_AR>
                   <a:Address2>Al Madeena Police Stations</a:Address2>
                   <a:Address2_AR>مركز شرطة المدينة</a:Address2_AR>
                   <a:EmiratesID>11</a:EmiratesID>
                   <a:Emirates>Umm Al Quwain</a:Emirates>
                   <a:Emirates_AR>أم القيوين</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.563729</a:Latitude>
                   <a:Longitude>55.551893</a:Longitude>
                   <a:Landmark>Al Madeena Police Stations</a:Landmark>
                   <a:Landmark_AR>مركز شرطة المدينة</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Raas</a:Area>
                   <a:AreaID>1207</a:AreaID>
                   <a:Area_AR>الراس</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:07:47</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:10</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1144</a:LocationID>
                   <a:Title>Tasheel office</a:Title>
                   <a:Title_AR>مكتب تسهيل</a:Title_AR>
                   <a:Address1>Celebration hall</a:Address1>
                   <a:Address1_AR>قاعه الأفراح</a:Address1_AR>
                   <a:Address2>Celebration hall</a:Address2>
                   <a:Address2_AR>قاعه الأفراح</a:Address2_AR>
                   <a:EmiratesID>11</a:EmiratesID>
                   <a:Emirates>Umm Al Quwain</a:Emirates>
                   <a:Emirates_AR>أم القيوين</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.506881</a:Latitude>
                   <a:Longitude>55.590957</a:Longitude>
                   <a:Landmark>Celebration hall</a:Landmark>
                   <a:Landmark_AR>قاعه الأفراح</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL RAMLAH - C</a:Area>
                   <a:AreaID>1209</a:AreaID>
                   <a:Area_AR>الرملة - 3</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:07:48</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:11</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1145</a:LocationID>
                   <a:Title>Umm Al Qawain Branch / Ladies Branch</a:Title>
                   <a:Title_AR>فرع أم القيوين</a:Title_AR>
                   <a:Address1>ADNOC Service Station</a:Address1>
                   <a:Address1_AR>محطة إنوك للبترول</a:Address1_AR>
                   <a:Address2>ADNOC Service Station</a:Address2>
                   <a:Address2_AR>محطة إنوك للبترول</a:Address2_AR>
                   <a:EmiratesID>11</a:EmiratesID>
                   <a:Emirates>Umm Al Quwain</a:Emirates>
                   <a:Emirates_AR>أم القيوين</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.540919</a:Latitude>
                   <a:Longitude>55.540423</a:Longitude>
                   <a:Landmark>ADNOC Service Station</a:Landmark>
                   <a:Landmark_AR>محطة إنوك للبترول</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>Al Haditha</a:Area>
                   <a:AreaID>1210</a:AreaID>
                   <a:Area_AR>الحديثة</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:07:49</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:09</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1165</a:LocationID>
                   <a:Title>Al Maya Super Market</a:Title>
                   <a:Title_AR>المايا سوبر ماركت</a:Title_AR>
                   <a:Address1>Masjid Othman bin Affan</a:Address1>
                   <a:Address1_AR>مسجد عثمان بن عفان</a:Address1_AR>
                   <a:Address2>Masjid Othman bin Affan</a:Address2>
                   <a:Address2_AR>مسجد عثمان بن عفان</a:Address2_AR>
                   <a:EmiratesID>2</a:EmiratesID>
                   <a:Emirates>Ajman</a:Emirates>
                   <a:Emirates_AR>عجمان</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.40150278</a:Latitude>
                   <a:Longitude>55.44396389</a:Longitude>
                   <a:Landmark>Masjid Othman bin Affan</a:Landmark>
                   <a:Landmark_AR>مسجد عثمان بن عفان</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL RASHIDIYA 3</a:Area>
                   <a:AreaID>1013</a:AreaID>
                   <a:Area_AR>الراشدية 3</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:20:53</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:09</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1167</a:LocationID>
                   <a:Title>ADNOC Petroleum station</a:Title>
                   <a:Title_AR>أدنوك الشامل</a:Title_AR>
                   <a:Address1>Ajman Traffice and Licensing</a:Address1>
                   <a:Address1_AR>مرور و ترخيص عجمان</a:Address1_AR>
                   <a:Address2>Ajman Traffice and Licensing</a:Address2>
                   <a:Address2_AR>مرور و ترخيص عجمان</a:Address2_AR>
                   <a:EmiratesID>2</a:EmiratesID>
                   <a:Emirates>Ajman</a:Emirates>
                   <a:Emirates_AR>عجمان</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.414722</a:Latitude>
                   <a:Longitude>55.512222</a:Longitude>
                   <a:Landmark>Ajman Traffice and Licensing</a:Landmark>
                   <a:Landmark_AR>مرور و ترخيص عجمان</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Hamidiya 1</a:Area>
                   <a:AreaID>1015</a:AreaID>
                   <a:Area_AR>الحميدية 1</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:20:54</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:05</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1168</a:LocationID>
                   <a:Title>Hamdan Centre</a:Title>
                   <a:Title_AR>حمدان سنتر</a:Title_AR>
                   <a:Address1>GMC Hospital</a:Address1>
                   <a:Address1_AR>مستشفى جي إم سي</a:Address1_AR>
                   <a:Address2>GMC Hospital</a:Address2>
                   <a:Address2_AR>مستشفى جي إم سي</a:Address2_AR>
                   <a:EmiratesID>2</a:EmiratesID>
                   <a:Emirates>Ajman</a:Emirates>
                   <a:Emirates_AR>عجمان</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.383329</a:Latitude>
                   <a:Longitude>55.463898</a:Longitude>
                   <a:Landmark>GMC Hospital</a:Landmark>
                   <a:Landmark_AR>مستشفى جي إم سي</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>Al Nuaimia 1</a:Area>
                   <a:AreaID>1016</a:AreaID>
                   <a:Area_AR>النعيمية 1</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:20:54</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>0</a:ServiceID>
                         <a:Title i:nil="true"/>
                         <a:Title_AR i:nil="true"/>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:06</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1169</a:LocationID>
                   <a:Title>Lulu Hypermarket</a:Title>
                   <a:Title_AR>لولو هايبرماركت</a:Title_AR>
                   <a:Address1>Ajman Municipality</a:Address1>
                   <a:Address1_AR>بلدية عجمان</a:Address1_AR>
                   <a:Address2>Ajman Municipality</a:Address2>
                   <a:Address2_AR>بلدية عجمان</a:Address2_AR>
                   <a:EmiratesID>2</a:EmiratesID>
                   <a:Emirates>Ajman</a:Emirates>
                   <a:Emirates_AR>عجمان</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.40685833</a:Latitude>
                   <a:Longitude>55.44395833</a:Longitude>
                   <a:Landmark>Ajman Municipality</a:Landmark>
                   <a:Landmark_AR>بلدية عجمان</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Bustan</a:Area>
                   <a:AreaID>1017</a:AreaID>
                   <a:Area_AR>البستان</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:20:55</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:05</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1170</a:LocationID>
                   <a:Title>Al Manama Hypermarket</a:Title>
                   <a:Title_AR>المنامة هايبر ماركت</a:Title_AR>
                   <a:Address1>Estemarat Services Ajman</a:Address1>
                   <a:Address1_AR>خدمات استمارات عجمان</a:Address1_AR>
                   <a:Address2>Estemarat Services Ajman</a:Address2>
                   <a:Address2_AR>خدمات استمارات عجمان</a:Address2_AR>
                   <a:EmiratesID>2</a:EmiratesID>
                   <a:Emirates>Ajman</a:Emirates>
                   <a:Emirates_AR>عجمان</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.389222</a:Latitude>
                   <a:Longitude>55.466194</a:Longitude>
                   <a:Landmark>Estemarat Services Ajman</a:Landmark>
                   <a:Landmark_AR>خدمات استمارات عجمان</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Nuaimia 1</a:Area>
                   <a:AreaID>1016</a:AreaID>
                   <a:Area_AR>النعيمية 1</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:20:55</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:04</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1171</a:LocationID>
                   <a:Title>Al Manama Hypermarket</a:Title>
                   <a:Title_AR>المنامة هايبر ماركت</a:Title_AR>
                   <a:Address1>Ajman Municipality</a:Address1>
                   <a:Address1_AR>بلدية عجمان</a:Address1_AR>
                   <a:Address2>Ajman Municipality</a:Address2>
                   <a:Address2_AR>بلدية عجمان</a:Address2_AR>
                   <a:EmiratesID>2</a:EmiratesID>
                   <a:Emirates>Ajman</a:Emirates>
                   <a:Emirates_AR>عجمان</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.406389</a:Latitude>
                   <a:Longitude>55.442222</a:Longitude>
                   <a:Landmark>Ajman Municipality</a:Landmark>
                   <a:Landmark_AR>بلدية عجمان</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Nakheel</a:Area>
                   <a:AreaID>1025</a:AreaID>
                   <a:Area_AR>النخيل</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:21:19</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:04</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1172</a:LocationID>
                   <a:Title>Safeer Mall</a:Title>
                   <a:Title_AR>سفير مول</a:Title_AR>
                   <a:Address1>Ajman university Old campus</a:Address1>
                   <a:Address1_AR>جامعة عجمان - المبنى القديم</a:Address1_AR>
                   <a:Address2>Ajman university Old campus</a:Address2>
                   <a:Address2_AR>جامعة عجمان - المبنى القديم</a:Address2_AR>
                   <a:EmiratesID>2</a:EmiratesID>
                   <a:Emirates>Ajman</a:Emirates>
                   <a:Emirates_AR>عجمان</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.39</a:Latitude>
                   <a:Longitude>55.445</a:Longitude>
                   <a:Landmark>Ajman university Old campus</a:Landmark>
                   <a:Landmark_AR>جامعة عجمان - المبنى القديم</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL NUAIMIA 3</a:Area>
                   <a:AreaID>1018</a:AreaID>
                   <a:Area_AR>النعيمية 3</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:21:20</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:02</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1173</a:LocationID>
                   <a:Title>Safeer Hypermarket</a:Title>
                   <a:Title_AR>سفير هايبرماركت</a:Title_AR>
                   <a:Address1>Al Rashidiya School</a:Address1>
                   <a:Address1_AR>مدرسة الراشدية</a:Address1_AR>
                   <a:Address2>Al Rashidiya School</a:Address2>
                   <a:Address2_AR>مدرسة الراشدية</a:Address2_AR>
                   <a:EmiratesID>2</a:EmiratesID>
                   <a:Emirates>Ajman</a:Emirates>
                   <a:Emirates_AR>عجمان</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.399349</a:Latitude>
                   <a:Longitude>55.502795</a:Longitude>
                   <a:Landmark>Al Rashidiya School</a:Landmark>
                   <a:Landmark_AR>مدرسة الراشدية</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Jerf 2</a:Area>
                   <a:AreaID>1014</a:AreaID>
                   <a:Area_AR>الجرف 2</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:21:20</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:03</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1174</a:LocationID>
                   <a:Title>UAE Exchange</a:Title>
                   <a:Title_AR>مركز الإمارات العربية المتحدة للصرافة</a:Title_AR>
                   <a:Address1>China mall</a:Address1>
                   <a:Address1_AR>السوق الصيني</a:Address1_AR>
                   <a:Address2>China mall</a:Address2>
                   <a:Address2_AR>السوق الصيني</a:Address2_AR>
                   <a:EmiratesID>2</a:EmiratesID>
                   <a:Emirates>Ajman</a:Emirates>
                   <a:Emirates_AR>عجمان</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.433611</a:Latitude>
                   <a:Longitude>55.526972</a:Longitude>
                   <a:Landmark>China mall</a:Landmark>
                   <a:Landmark_AR>السوق الصيني</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL JERF INDUSTRIAL 1</a:Area>
                   <a:AreaID>1019</a:AreaID>
                   <a:Area_AR>الجرف الصناعية 1</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:21:20</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:04</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1175</a:LocationID>
                   <a:Title>Ajman markets Ccoperative Society</a:Title>
                   <a:Title_AR>جمعية أسواق عجمان التعاونية</a:Title_AR>
                   <a:Address1>Ajman Sports Club</a:Address1>
                   <a:Address1_AR>نادي عجمان الرياضي</a:Address1_AR>
                   <a:Address2>Ajman Sports Club</a:Address2>
                   <a:Address2_AR>نادي عجمان الرياضي</a:Address2_AR>
                   <a:EmiratesID>2</a:EmiratesID>
                   <a:Emirates>Ajman</a:Emirates>
                   <a:Emirates_AR>عجمان</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.394444</a:Latitude>
                   <a:Longitude>55.454167</a:Longitude>
                   <a:Landmark>Ajman Sports Club</a:Landmark>
                   <a:Landmark_AR>نادي عجمان الرياضي</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL RASHIDIYA 1</a:Area>
                   <a:AreaID>1020</a:AreaID>
                   <a:Area_AR>الراشدية 1</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:21:20</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:03</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1176</a:LocationID>
                   <a:Title>Ajman markets Ccoperative Society</a:Title>
                   <a:Title_AR>جمعية أسواق عجمان التعاونية</a:Title_AR>
                   <a:Address1>Al Jerf Park</a:Address1>
                   <a:Address1_AR>حديقة الجرف</a:Address1_AR>
                   <a:Address2>Al Jerf Park</a:Address2>
                   <a:Address2_AR>حديقة الجرف</a:Address2_AR>
                   <a:EmiratesID>2</a:EmiratesID>
                   <a:Emirates>Ajman</a:Emirates>
                   <a:Emirates_AR>عجمان</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.42554444</a:Latitude>
                   <a:Longitude>55.50100278</a:Longitude>
                   <a:Landmark>Al Jerf Park</a:Landmark>
                   <a:Landmark_AR>حديقة الجرف</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Jerf 1</a:Area>
                   <a:AreaID>1021</a:AreaID>
                   <a:Area_AR>الجرف 1</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:21:21</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:18:58</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1177</a:LocationID>
                   <a:Title>Ajman markets Ccoperative Society</a:Title>
                   <a:Title_AR>جمعية أسواق عجمان التعاونية</a:Title_AR>
                   <a:Address1>Honda Showroom</a:Address1>
                   <a:Address1_AR>معرض سيارات هوندا</a:Address1_AR>
                   <a:Address2>Honda Showroom</a:Address2>
                   <a:Address2_AR>معرض سيارات هوندا</a:Address2_AR>
                   <a:EmiratesID>2</a:EmiratesID>
                   <a:Emirates>Ajman</a:Emirates>
                   <a:Emirates_AR>عجمان</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.400368</a:Latitude>
                   <a:Longitude>55.433469</a:Longitude>
                   <a:Landmark>Honda Showroom</a:Landmark>
                   <a:Landmark_AR>معرض سيارات هوندا</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL RUMAILAH 2</a:Area>
                   <a:AreaID>1022</a:AreaID>
                   <a:Area_AR>الرميلة 2</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-19T18:21:21</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:19:00</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1178</a:LocationID>
                   <a:Title>Alam Supermarket</a:Title>
                   <a:Title_AR>سوبرماركت عالم</a:Title_AR>
                   <a:Address1>Masjid Al Furqan</a:Address1>
                   <a:Address1_AR>مسجد الفرقان</a:Address1_AR>
                   <a:Address2>Masjid Al Furqan</a:Address2>
                   <a:Address2_AR>مسجد الفرقان</a:Address2_AR>
                   <a:EmiratesID>2</a:EmiratesID>
                   <a:Emirates>Ajman</a:Emirates>
                   <a:Emirates_AR>عجمان</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.405765</a:Latitude>
                   <a:Longitude>55.437355</a:Longitude>
                   <a:Landmark>Masjid Al Furqan</a:Landmark>
                   <a:Landmark_AR>مسجد الفرقان</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Nakheel</a:Area>
                   <a:AreaID>1025</a:AreaID>
                   <a:Area_AR>النخيل</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-20T09:44:21</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:18:50</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1179</a:LocationID>
                   <a:Title>Dana Mart</a:Title>
                   <a:Title_AR>دانا مارت</a:Title_AR>
                   <a:Address1>China mall Ajman</a:Address1>
                   <a:Address1_AR>السوق الصيني عجمان</a:Address1_AR>
                   <a:Address2>China mall Ajman</a:Address2>
                   <a:Address2_AR>السوق الصيني عجمان</a:Address2_AR>
                   <a:EmiratesID>2</a:EmiratesID>
                   <a:Emirates>Ajman</a:Emirates>
                   <a:Emirates_AR>عجمان</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.432692</a:Latitude>
                   <a:Longitude>55.531644</a:Longitude>
                   <a:Landmark>China mall Ajman</a:Landmark>
                   <a:Landmark_AR>السوق الصيني عجمان</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL JERF INDUSTRIAL 1</a:Area>
                   <a:AreaID>1019</a:AreaID>
                   <a:Area_AR>الجرف الصناعية 1</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-20T09:44:23</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:18:50</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1180</a:LocationID>
                   <a:Title>Al Manama Hypermarket</a:Title>
                   <a:Title_AR>المنامة هايبر ماركت</a:Title_AR>
                   <a:Address1>General Directorate of Risedency and foreigners affairs</a:Address1>
                   <a:Address1_AR>الإدارة العامة للإقامة وشؤون الأجانب</a:Address1_AR>
                   <a:Address2>General Directorate of Risedency and foreigners affairs</a:Address2>
                   <a:Address2_AR>الإدارة العامة للإقامة وشؤون الأجانب</a:Address2_AR>
                   <a:EmiratesID>2</a:EmiratesID>
                   <a:Emirates>Ajman</a:Emirates>
                   <a:Emirates_AR>عجمان</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.405856</a:Latitude>
                   <a:Longitude>55.50755</a:Longitude>
                   <a:Landmark>General Directorate of Risedency and foreigners affairs</a:Landmark>
                   <a:Landmark_AR>الإدارة العامة للإقامة وشؤون الأجانب</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Hamidiya 1</a:Area>
                   <a:AreaID>1015</a:AreaID>
                   <a:Area_AR>الحميدية 1</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-20T09:44:23</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:18:49</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1181</a:LocationID>
                   <a:Title>Ajman Branch</a:Title>
                   <a:Title_AR>فرع عجمان</a:Title_AR>
                   <a:Address1>Al Nuaimi motors</a:Address1>
                   <a:Address1_AR>النعيمي موتورز</a:Address1_AR>
                   <a:Address2>Al Nuaimi motors</a:Address2>
                   <a:Address2_AR>النعيمي موتورز</a:Address2_AR>
                   <a:EmiratesID>2</a:EmiratesID>
                   <a:Emirates>Ajman</a:Emirates>
                   <a:Emirates_AR>عجمان</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.392534</a:Latitude>
                   <a:Longitude>55.431059</a:Longitude>
                   <a:Landmark>Al Nuaimi motors</a:Landmark>
                   <a:Landmark_AR>النعيمي موتورز</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>AL NUAIMIA 3</a:Area>
                   <a:AreaID>1018</a:AreaID>
                   <a:Area_AR>النعيمية 3</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-20T09:44:23</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:18:49</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1182</a:LocationID>
                   <a:Title>Al Nuaimiyah Branch</a:Title>
                   <a:Title_AR>فرع النعيمية</a:Title_AR>
                   <a:Address1>GMC Hospital</a:Address1>
                   <a:Address1_AR>مستشفى جي إم سي</a:Address1_AR>
                   <a:Address2>GMC Hospital</a:Address2>
                   <a:Address2_AR>مستشفى جي إم سي</a:Address2_AR>
                   <a:EmiratesID>2</a:EmiratesID>
                   <a:Emirates>Ajman</a:Emirates>
                   <a:Emirates_AR>عجمان</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.38006667</a:Latitude>
                   <a:Longitude>55.460625</a:Longitude>
                   <a:Landmark>GMC Hospital</a:Landmark>
                   <a:Landmark_AR>مستشفى جي إم سي</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Nuaimia 1</a:Area>
                   <a:AreaID>1016</a:AreaID>
                   <a:Area_AR>النعيمية 1</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-20T09:44:38</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:18:49</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1183</a:LocationID>
                   <a:Title>China Mall Ajman</a:Title>
                   <a:Title_AR>السوق الصيني في عجمان</a:Title_AR>
                   <a:Address1>Intersection of Shiek Mohamed bin Rashid road and Sheik Ammar bin Humaid road</a:Address1>
                   <a:Address1_AR>تقاطع شارع الشيخ محمد بن راشد مع شارع الشيخ عمار بن حميد</a:Address1_AR>
                   <a:Address2>Intersection of Shiek Mohamed bin Rashid road and Sheik Ammar bin Humaid road</a:Address2>
                   <a:Address2_AR>تقاطع شارع الشيخ محمد بن راشد مع شارع الشيخ عمار بن حميد</a:Address2_AR>
                   <a:EmiratesID>2</a:EmiratesID>
                   <a:Emirates>Ajman</a:Emirates>
                   <a:Emirates_AR>عجمان</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.428692</a:Latitude>
                   <a:Longitude>55.522976</a:Longitude>
                   <a:Landmark>Intersection of Shiek Mohamed bin Rashid road and Sheik Ammar bin Humaid road</a:Landmark>
                   <a:Landmark_AR>تقاطع شارع الشيخ محمد بن راشد مع شارع الشيخ عمار بن حميد</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL JERF INDUSTRIAL 1</a:Area>
                   <a:AreaID>1019</a:AreaID>
                   <a:Area_AR>الجرف الصناعية 1</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-20T09:46:07</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:18:48</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1184</a:LocationID>
                   <a:Title>Nesto Hypermarket</a:Title>
                   <a:Title_AR>نستو هايبرماركت</a:Title_AR>
                   <a:Address1>Al Rashidiya School</a:Address1>
                   <a:Address1_AR>مدرسة الراشدية</a:Address1_AR>
                   <a:Address2>Al Rashidiya School</a:Address2>
                   <a:Address2_AR>مدرسة الراشدية</a:Address2_AR>
                   <a:EmiratesID>2</a:EmiratesID>
                   <a:Emirates>Ajman</a:Emirates>
                   <a:Emirates_AR>عجمان</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.40083</a:Latitude>
                   <a:Longitude>55.504949</a:Longitude>
                   <a:Landmark>Al Rashidiya School</a:Landmark>
                   <a:Landmark_AR>مدرسة الراشدية</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Nuaimia 1</a:Area>
                   <a:AreaID>1016</a:AreaID>
                   <a:Area_AR>النعيمية 1</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-20T09:46:27</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:23:36</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1185</a:LocationID>
                   <a:Title>Shrouq Plaza</a:Title>
                   <a:Title_AR>الشروق بلازا</a:Title_AR>
                   <a:Address1>Al Zahra round about</a:Address1>
                   <a:Address1_AR>دوّار الزهرة</a:Address1_AR>
                   <a:Address2>Al Zahra round about</a:Address2>
                   <a:Address2_AR>دوّار الزهرة</a:Address2_AR>
                   <a:EmiratesID>2</a:EmiratesID>
                   <a:Emirates>Ajman</a:Emirates>
                   <a:Emirates_AR>عجمان</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.383126</a:Latitude>
                   <a:Longitude>55.507145</a:Longitude>
                   <a:Landmark>Al Zahra round about</a:Landmark>
                   <a:Landmark_AR>دوّار الزهرة</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Rawda 2</a:Area>
                   <a:AreaID>1024</a:AreaID>
                   <a:Area_AR>الروضة 2</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-20T09:46:28</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:18:48</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1186</a:LocationID>
                   <a:Title>Ajman University</a:Title>
                   <a:Title_AR>جامعة عجمان</a:Title_AR>
                   <a:Address1>Drivers &amp; Vehicles Licensing Department</a:Address1>
                   <a:Address1_AR>إدارة  ترخيص الآليات والسائقين</a:Address1_AR>
                   <a:Address2>Drivers &amp; Vehicles Licensing Department</a:Address2>
                   <a:Address2_AR>إدارة  ترخيص الآليات والسائقين</a:Address2_AR>
                   <a:EmiratesID>2</a:EmiratesID>
                   <a:Emirates>Ajman</a:Emirates>
                   <a:Emirates_AR>عجمان</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.413806</a:Latitude>
                   <a:Longitude>55.503861</a:Longitude>
                   <a:Landmark>Drivers &amp; Vehicles Licensing Department</a:Landmark>
                   <a:Landmark_AR>إدارة  ترخيص الآليات والسائقين</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Jerf 1</a:Area>
                   <a:AreaID>1021</a:AreaID>
                   <a:Area_AR>الجرف 1</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-20T09:46:28</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:18:48</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1187</a:LocationID>
                   <a:Title>Safeer Hypermarket</a:Title>
                   <a:Title_AR>سفير هايبر ماركت</a:Title_AR>
                   <a:Address1>Ajman Sports Club</a:Address1>
                   <a:Address1_AR>نادي عجمان الرياضي</a:Address1_AR>
                   <a:Address2>Ajman Sports Club</a:Address2>
                   <a:Address2_AR>نادي عجمان الرياضي</a:Address2_AR>
                   <a:EmiratesID>2</a:EmiratesID>
                   <a:Emirates>Ajman</a:Emirates>
                   <a:Emirates_AR>عجمان</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.393155</a:Latitude>
                   <a:Longitude>55.455359</a:Longitude>
                   <a:Landmark>Ajman Sports Club</a:Landmark>
                   <a:Landmark_AR>نادي عجمان الرياضي</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AL RASHIDIYA 1</a:Area>
                   <a:AreaID>1020</a:AreaID>
                   <a:Area_AR>الراشدية 1</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-20T09:48:59</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:23:36</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1188</a:LocationID>
                   <a:Title>Palm Center</a:Title>
                   <a:Title_AR>مركز النخلة</a:Title_AR>
                   <a:Address1>Ajman Municipality</a:Address1>
                   <a:Address1_AR>بلدية عجمان</a:Address1_AR>
                   <a:Address2>Ajman Municipality</a:Address2>
                   <a:Address2_AR>بلدية عجمان</a:Address2_AR>
                   <a:EmiratesID>2</a:EmiratesID>
                   <a:Emirates>Ajman</a:Emirates>
                   <a:Emirates_AR>عجمان</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.40272222</a:Latitude>
                   <a:Longitude>55.51411111</a:Longitude>
                   <a:Landmark>Ajman Municipality</a:Landmark>
                   <a:Landmark_AR>بلدية عجمان</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Al Hamidiya 1</a:Area>
                   <a:AreaID>1015</a:AreaID>
                   <a:Area_AR>الحميدية 1</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-20T09:49:54</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:23:35</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1189</a:LocationID>
                   <a:Title>Nesto Hypermarket</a:Title>
                   <a:Title_AR>نستو هايبرماركت</a:Title_AR>
                   <a:Address1>Arabian Motors - Nissan Auto Service Center</a:Address1>
                   <a:Address1_AR>العربية للسيارات - مركز خدمة نيسان</a:Address1_AR>
                   <a:Address2>Arabian Motors - Nissan Auto Service Center</a:Address2>
                   <a:Address2_AR>العربية للسيارات - مركز خدمة نيسان</a:Address2_AR>
                   <a:EmiratesID>2</a:EmiratesID>
                   <a:Emirates>Ajman</a:Emirates>
                   <a:Emirates_AR>عجمان</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.3783</a:Latitude>
                   <a:Longitude>56.463389</a:Longitude>
                   <a:Landmark>Arabian Motors - Nissan Auto Service Center</a:Landmark>
                   <a:Landmark_AR>العربية للسيارات - مركز خدمة نيسان</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>AJMAN INDUSTRIAL 2</a:Area>
                   <a:AreaID>1023</a:AreaID>
                   <a:Area_AR>عجمان الصناعية  2</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-20T10:00:15</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:18:51</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1190</a:LocationID>
                   <a:Title>ADNOC Petroleum station</a:Title>
                   <a:Title_AR>محطة بترول أدنوك</a:Title_AR>
                   <a:Address1>Tas-heel</a:Address1>
                   <a:Address1_AR>تسهيل</a:Address1_AR>
                   <a:Address2>Tas-heel</a:Address2>
                   <a:Address2_AR>تسهيل</a:Address2_AR>
                   <a:EmiratesID>6</a:EmiratesID>
                   <a:Emirates>Fujairah</a:Emirates>
                   <a:Emirates_AR>الفجيرة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.12226389</a:Latitude>
                   <a:Longitude>56.34845833</a:Longitude>
                   <a:Landmark>Tas-heel</a:Landmark>
                   <a:Landmark_AR>تسهيل</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Sheikh Khalifa Bin Zayed Rd</a:Area>
                   <a:AreaID>1137</a:AreaID>
                   <a:Area_AR>شارع الشيخ خليفة بن زايد</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-20T13:02:41</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:18:59</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1191</a:LocationID>
                   <a:Title>Fujairah Branch</a:Title>
                   <a:Title_AR>فرع الفجيرة</a:Title_AR>
                   <a:Address1>Opposite Etisalat</a:Address1>
                   <a:Address1_AR>مقابل مبنى اتصالات</a:Address1_AR>
                   <a:Address2>Opposite Etisalat</a:Address2>
                   <a:Address2_AR>مقابل مبنى اتصالات</a:Address2_AR>
                   <a:EmiratesID>6</a:EmiratesID>
                   <a:Emirates>Fujairah</a:Emirates>
                   <a:Emirates_AR>الفجيرة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.12242778</a:Latitude>
                   <a:Longitude>56.32925</a:Longitude>
                   <a:Landmark>Opposite Etisalat</a:Landmark>
                   <a:Landmark_AR>مقابل مبنى اتصالات</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 8 PM</a:Timings>
                   <a:Area>Sheikh Khalifa Bin Zayed Rd</a:Area>
                   <a:AreaID>1137</a:AreaID>
                   <a:Area_AR>شارع الشيخ خليفة بن زايد</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 8 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-20T13:02:41</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>6</a:ServiceID>
                         <a:Title>Johara</a:Title>
                         <a:Title_AR>جوهرة</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:18:58</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1192</a:LocationID>
                   <a:Title>Century Mall</a:Title>
                   <a:Title_AR>سنتشوري مول</a:Title_AR>
                   <a:Address1>Safeer Mall - Kuwait Road</a:Address1>
                   <a:Address1_AR>سفير مول شارع الكويت</a:Address1_AR>
                   <a:Address2>Safeer Mall - Kuwait Road</a:Address2>
                   <a:Address2_AR>سفير مول شارع الكويت</a:Address2_AR>
                   <a:EmiratesID>6</a:EmiratesID>
                   <a:Emirates>Fujairah</a:Emirates>
                   <a:Emirates_AR>الفجيرة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.15719167</a:Latitude>
                   <a:Longitude>56.34972778</a:Longitude>
                   <a:Landmark>Safeer Mall - Kuwait Road</a:Landmark>
                   <a:Landmark_AR>سفير مول شارع الكويت</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Fujairah Cornish</a:Area>
                   <a:AreaID>1138</a:AreaID>
                   <a:Area_AR>كورنيش الفجيرة</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-20T13:02:42</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:18:58</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1193</a:LocationID>
                   <a:Title>ADNOC Petroleum station</a:Title>
                   <a:Title_AR>محطة بترول أدنوك</a:Title_AR>
                   <a:Address1>Friday Market</a:Address1>
                   <a:Address1_AR>سسوق الجمعة</a:Address1_AR>
                   <a:Address2>Friday Market</a:Address2>
                   <a:Address2_AR>سسوق الجمعة</a:Address2_AR>
                   <a:EmiratesID>6</a:EmiratesID>
                   <a:Emirates>Fujairah</a:Emirates>
                   <a:Emirates_AR>الفجيرة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.29204444</a:Latitude>
                   <a:Longitude>56.11779722</a:Longitude>
                   <a:Landmark>Friday Market</a:Landmark>
                   <a:Landmark_AR>سسوق الجمعة</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Masafi-Fujairah</a:Area>
                   <a:AreaID>1135</a:AreaID>
                   <a:Area_AR>مسافي - الفجيرة</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-20T13:02:42</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:18:57</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1194</a:LocationID>
                   <a:Title>Lulu Hypermarket</a:Title>
                   <a:Title_AR>لولو هايبرماركت</a:Title_AR>
                   <a:Address1>Lantern Round about</a:Address1>
                   <a:Address1_AR>دوار الفنار</a:Address1_AR>
                   <a:Address2>Lantern Round about</a:Address2>
                   <a:Address2_AR>دوار الفنار</a:Address2_AR>
                   <a:EmiratesID>6</a:EmiratesID>
                   <a:Emirates>Fujairah</a:Emirates>
                   <a:Emirates_AR>الفجيرة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.58895278</a:Latitude>
                   <a:Longitude>56.27257778</a:Longitude>
                   <a:Landmark>Lantern Round about</a:Landmark>
                   <a:Landmark_AR>دوار الفنار</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Dibba Al Fujairah</a:Area>
                   <a:AreaID>1136</a:AreaID>
                   <a:Area_AR>دبا الفجيرة</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-20T13:02:42</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:18:57</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1195</a:LocationID>
                   <a:Title>Dibba-Fujairah Branch</a:Title>
                   <a:Title_AR>فرع دبا الفجيرة</a:Title_AR>
                   <a:Address1>Dibba Courts</a:Address1>
                   <a:Address1_AR>محاكم دبا</a:Address1_AR>
                   <a:Address2>Dibba Courts</a:Address2>
                   <a:Address2_AR>محاكم دبا</a:Address2_AR>
                   <a:EmiratesID>6</a:EmiratesID>
                   <a:Emirates>Fujairah</a:Emirates>
                   <a:Emirates_AR>الفجيرة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.596774</a:Latitude>
                   <a:Longitude>56.271441</a:Longitude>
                   <a:Landmark>Dibba Courts</a:Landmark>
                   <a:Landmark_AR>محاكم دبا</a:Landmark_AR>
                   <a:Timings>Saturday to Thursday: 8 AM – 2 PM</a:Timings>
                   <a:Area>Dibba Al Fujairah</a:Area>
                   <a:AreaID>1136</a:AreaID>
                   <a:Area_AR>دبا الفجيرة</a:Area_AR>
                   <a:Timings_AR>من السبت إلى الخميس: 8 صباحاً الى 2 مساءً</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-20T13:02:42</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>1</a:ServiceID>
                         <a:Title>Branch</a:Title>
                         <a:Title_AR>الفروع</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                      <a:service>
                         <a:ServiceID>5</a:ServiceID>
                         <a:Title>CDM/CCDM</a:Title>
                         <a:Title_AR>جهاز إيداع النقد / الشيكات</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:18:58</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1196</a:LocationID>
                   <a:Title>EMARAT Petroleum Station</a:Title>
                   <a:Title_AR>محطة بترول الإمارات</a:Title_AR>
                   <a:Address1>Civil Defence Dibba Al Hoson</a:Address1>
                   <a:Address1_AR>الدفاع المدني دبا الحصن</a:Address1_AR>
                   <a:Address2>Civil Defence Dibba Al Hoson</a:Address2>
                   <a:Address2_AR>الدفاع المدني دبا الحصن</a:Address2_AR>
                   <a:EmiratesID>6</a:EmiratesID>
                   <a:Emirates>Fujairah</a:Emirates>
                   <a:Emirates_AR>الفجيرة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.59730833</a:Latitude>
                   <a:Longitude>56.28111111</a:Longitude>
                   <a:Landmark>Civil Defence Dibba Al Hoson</a:Landmark>
                   <a:Landmark_AR>الدفاع المدني دبا الحصن</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Dibba Al Fujairah</a:Area>
                   <a:AreaID>1136</a:AreaID>
                   <a:Area_AR>دبا الفجيرة</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-20T13:02:43</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:18:50</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1197</a:LocationID>
                   <a:Title>Safeer Mall</a:Title>
                   <a:Title_AR>سفير مول</a:Title_AR>
                   <a:Address1>Fuajrah Municipality</a:Address1>
                   <a:Address1_AR>بلدية الفجيرة</a:Address1_AR>
                   <a:Address2>Fuajrah Municipality</a:Address2>
                   <a:Address2_AR>بلدية الفجيرة</a:Address2_AR>
                   <a:EmiratesID>6</a:EmiratesID>
                   <a:Emirates>Fujairah</a:Emirates>
                   <a:Emirates_AR>الفجيرة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.127337</a:Latitude>
                   <a:Longitude>56.335173</a:Longitude>
                   <a:Landmark>Fuajrah Municipality</a:Landmark>
                   <a:Landmark_AR>بلدية الفجيرة</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>municiaplity</a:Area>
                   <a:AreaID>1139</a:AreaID>
                   <a:Area_AR>البلدية</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-20T13:02:43</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:18:56</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
                <a:Locations>
                   <a:IsPublished>true</a:IsPublished>
                   <a:LocationID>1198</a:LocationID>
                   <a:Title>ENOC Petroleum Station</a:Title>
                   <a:Title_AR>محطة بترول إينوك</a:Title_AR>
                   <a:Address1>Fish round about</a:Address1>
                   <a:Address1_AR>دوار السمكة</a:Address1_AR>
                   <a:Address2>Fish round about</a:Address2>
                   <a:Address2_AR>دوار السمكة</a:Address2_AR>
                   <a:EmiratesID>6</a:EmiratesID>
                   <a:Emirates>Fujairah</a:Emirates>
                   <a:Emirates_AR>الفجيرة</a:Emirates_AR>
                   <a:Telephone>+971 4 609 2222</a:Telephone>
                   <a:Fax/>
                   <a:Email>contactus@dib.ae</a:Email>
                   <a:Latitude>25.12829167</a:Latitude>
                   <a:Longitude>56.35673611</a:Longitude>
                   <a:Landmark>Fish round about</a:Landmark>
                   <a:Landmark_AR>دوار السمكة</a:Landmark_AR>
                   <a:Timings>24 Hours a Day, 7 Days a Week</a:Timings>
                   <a:Area>Fujairah Cornish</a:Area>
                   <a:AreaID>1138</a:AreaID>
                   <a:Area_AR>كورنيش الفجيرة</a:Area_AR>
                   <a:Timings_AR>جميع الخدمات متاحة على مدار الساعة في كافة أيام الأسبوع</a:Timings_AR>
                   <a:creationTimeStamp>2016-10-20T13:02:43</a:creationTimeStamp>
                   <a:Services>
                      <a:service>
                         <a:ServiceID>2</a:ServiceID>
                         <a:Title>ATM</a:Title>
                         <a:Title_AR>جهاز الصراف الآلي</a:Title_AR>
                         <a:MobileVersion i:nil="true"/>
                      </a:service>
                   </a:Services>
                   <a:updateTimeStamp>2016-10-20T16:18:57</a:updateTimeStamp>
                   <a:BranchID/>
                   <a:MobileVersion/>
                </a:Locations>
             </GetLocationsResult>
          </GetLocationsResponse>
       </s:Body>
    </s:Envelope>
    """
    
    
    #### For local dev
    # slot_location = "25.194376586529103, 55.29315972235436"
    # from f.base import *
    ####
    
    # Prepare use location
    slot_user_lat = slot_location.split(',')[0]
    slot_user_long = slot_location.split(',')[1]
    
    
    # Prepare API Response
    location_service_response = replace_nulls(xml_to_dict(location_service_response))
    locations = get_value_of(location_service_response,"Locations")
    
    
    def calculate_distances(user_lat:str,user_long:str,locations):
        """This functino implements haversine distance calculation between a single point
        (User's Location) and a list of latitude and longitude values
    
        Args:
            user_lat (str): User's Latitude
            user_long (str): User's Longitude
            locations (List[dict]): A dictionary containing Latitude and longidude
        """
        
        from math import radians, cos, sin, asin, sqrt
        R = 6371
        
        # Prepare use coordinates
        user_lat = radians(float(user_lat))
        user_long = radians(float(user_long))
        
        for location in locations:
            location["Latitude_radian"] = radians(float(location["Latitude"]))
            location["Longitude_radian"] = radians(float(location["Longitude"]))
            
            dlong = location["Longitude_radian"] - user_long
            dlat = location["Latitude_radian"] - user_lat
            a = sin(dlat/2)**2 + cos(user_lat)*cos(location["Latitude_radian"])*sin(dlong/2)**2
            c = 2 * asin(sqrt(a))
            location["Distance"] = c*R
        
    def filter_locations(locations,location_types):
        ret = []
        for location in locations:
            services = location.get("Services")
            if isinstance(services.get("service"),list):
                for i in services.get("service"):
                    if i.get("Title") in location_types:
                        ret.append(location)
            else:
                if location.get("service",{}).get("Title") in location_types:
                    ret.append(location)   
        return ret
     
    def get_link_from_lat_long(lat,long):
       import urllib
       params = {
          "query":",".join([str(lat),str(long)])
       }
       
       # Parse the base URL to extract any existing query parameters
       url_parts = urllib.parse.urlparse("https://www.google.com/maps/search/?api=1")
    
       # Extract the existing query parameters as a dictionary
       existing_params = urllib.parse.parse_qs(url_parts.query)
    
       # Update the existing parameters with the new ones
       existing_params.update(params)
    
       # Convert the updated parameters back to a query string
       updated_query = urllib.parse.urlencode(existing_params, doseq=True)
    
       # Create a new URL with the updated query string
       new_url = urllib.parse.urlunparse((
          url_parts.scheme,
          url_parts.netloc,
          url_parts.path,
          url_parts.params,
          updated_query,
          url_parts.fragment
       ))
    
       return new_url
        
    def build_location_utter(index,location,gmaps_link):
        ret = str(index)+". "
        ret += "*"+location.get("Title")+"*" +"\n"
        ret+= location.get("Address1")+", "+location.get("Address2")+"\n\n"
        
        ret+="🕒 Regular Working Hours:\n"
        ret+=location.get("Timings") +"\n"
        ret+="Location Map:\n"
        ret+=f"👉🏻{gmaps_link}\n\n"
        
        return ret
     
    locations = filter_locations(locations,["ATM"])
    calculate_distances(slot_user_lat,slot_user_long,locations)
    locations.sort(key= lambda x:x.get("Distance"))
    
    slot_nearest_atms = ""
    for index ,location in enumerate(locations[:2]):
        gmaps_link = get_link_from_lat_long(location.get("Latitude"),location.get("Longitude"))
        slot_nearest_atms+=build_location_utter(index+1,location,gmaps_link)
        
    
    print(slot_nearest_atms)
