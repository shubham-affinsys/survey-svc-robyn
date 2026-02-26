def run():
    global slot_user_lat
    global slot_user_long
    global slot_found_locations
    global slot_user_lat
    global slot_user_long
    global slot_found_locations
    global slot_nearest_atms
    global slot_nearest_atms
    global slot_nearest_atms
    global slot_location
    global slot_location
    
    
    #### For local dev
    # slot_location = "25.194376586529103, 55.29315972235436"
    # from f.base import *
    ####
    
    # Prepare use location
    slot_user_lat = slot_location.split(',')[0]
    slot_user_long = slot_location.split(',')[1]
    
    
    # Prepare API Response
    from cache import cache
    import json
    from datetime import datetime
    locations = cache.get("ATM_BRANCH_LOCATIONS",None)
    locations = replace_nulls(locations)
    
    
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
                        break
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
        ret += "*"+( location.get("Title","") or "ATM" )+"*" +"\n"
        
        
        if not location.get("Address1","") and not location.get("Address2",""):
            ret+="\n"
    
        else:
            adrs = [location.get("Address1",""),location.get("Address2","")]
            adrs = list(filter(lambda x:x,adrs))
            ret += ",".join(adrs) +"\n\n"
        
        services = location.get("Services")
        temp_str = ""
        if isinstance(services,list):
            pass
        else:
            for service in services["service"]:
                if service["Title"] in ["ATM", "CDM/CCDM"]:
                    if temp_str:
                        temp_str += ", " + service["Title"]
                    else:
                        temp_str += service["Title"]
            ret+="🏧 *"+temp_str+"*"+"\n\n"
        
        if location.get("Timings",""):
            ret+="🕒 *Regular Working Hours:*\n"
            ret+=location.get("Timings","") +"\n"
        ret+="Location Map:\n"
        ret+=f"👉🏻{gmaps_link}\n\n"
        
        return ret
     
    locations = filter_locations(locations,["ATM","CDM/CCDM"])
    calculate_distances(slot_user_lat,slot_user_long,locations)
    locations.sort(key= lambda x:x.get("Distance"))
    
    slot_found_locations = "no"
    if len(locations)>=2:
        slot_found_locations = "yes"            
        slot_nearest_atms = ""
        for index ,location in enumerate(locations[:2]):
            gmaps_link = get_link_from_lat_long(location.get("Latitude",""),location.get("Longitude",""))
            slot_nearest_atms+=build_location_utter(index+1,location,gmaps_link)
     
    
        print(slot_nearest_atms)
