from base_enums import Location

#create new controller class for lacation oprations
class LocationManager:

    @staticmethod
    def get_location_from_string(location_as_string):
        for location in Location:
            if location.name == location_as_string:
                return location
        raise Exception("No location could be found for given location parameter.")
        
    @staticmethod
    def get_location_from_id(location_id):
        for location in Location:
            if location.value == location_id:
                return location
        raise Exception("No location could be found for given location parameter: Location ID: " + str(location_id))